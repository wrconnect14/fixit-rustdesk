"""Run in a fresh Windows x64 CI runner after packaging, without starting a session."""
from hashlib import sha256
import os
from pathlib import Path
import struct
import subprocess

import pefile

APP = "FixIT Suporte Remoto"
EXE = Path("FixIT-Suporte.exe").resolve()
RUNNER = Path("rustdesk") / (APP + ".exe")
ICO_HASH = "eacb217f51264d723046187865b32c080d578201f62d72db26f2379315b1309e"
PNG_HASH = "b611cf629e59c85cb03a7cabbefb936b482fd64fcf588ed9ecf301395afb18ca"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def check_pe(path, icons):
    with pefile.PE(str(path), fast_load=True) as pe:
        require(pe.FILE_HEADER.Machine == 0x8664 and pe.OPTIONAL_HEADER.Magic == 0x20B,
                f"{path}: expected AMD64 PE32+")
        pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_RESOURCE"]])
        strings = next(item.StringTable[0].entries for section in pe.FileInfo
                       for item in section if item.Key == b"StringFileInfo")
        for key in [b"FileDescription", b"ProductName"]:
            require(strings[key].decode() == APP, f"{path}: incorrect {key}")
        require(b"Purslane" in strings[b"LegalCopyright"], f"{path}: missing original credit")
        if path == EXE:
            require(strings[b"OriginalFilename"].decode() == path.name, "OriginalFilename")
        resources = {e.id: e for e in pe.DIRECTORY_ENTRY_RESOURCE.entries}
        group = resources[14].directory.entries[0].directory.entries[0].data.struct
        data = pe.get_data(group.OffsetToData, group.Size)
        frames = {e.id: e.directory.entries[0].data.struct for e in resources[3].directory.entries}
        embedded = set()
        for i in range(struct.unpack_from("<H", data, 4)[0]):
            frame = frames[struct.unpack_from("<H", data, 6 + i * 14 + 12)[0]]
            embedded.add(pe.get_data(frame.OffsetToData, frame.Size))
        require(icons == embedded, f"{path}: unexpected icon frames")
    print(f"{path.name}: x64, version resources and {len(icons)} icon frames OK")


def main():
    ico = Path("res/icon.ico")
    for path in [ico, Path("res/tray-icon.ico"), Path("flutter/windows/runner/resources/app_icon.ico")]:
        require(digest(path) == ICO_HASH, f"Unexpected ICO: {path}")
    data = ico.read_bytes()
    icons = set()
    for i in range(struct.unpack_from("<H", data, 4)[0]):
        size, offset = struct.unpack_from("<II", data, 6 + 16 * i + 8)
        icons.add(data[offset:offset + size])
    require(len(icons) == 7, "ICO must have seven distinct sizes")
    for path in [EXE, RUNNER]:
        check_pe(path, icons)
    for name in ["icon.png", "logo.png", "logo_light.png", "logo_dark.png"]:
        path = Path("data/flutter_assets/assets") / name
        require(digest(Path("rustdesk") / path) == PNG_HASH, f"Flutter asset mismatch: {name}")
    for name in ["librustdesk.dll", "flutter_windows.dll", "WindowInjection.dll",
                 "data/app.so", "LICENCE", "SOURCE.txt"]:
        require((Path("rustdesk") / name).stat().st_size > 0, f"Missing {name}")
    # A Windows GUI launcher may not forward stdout. Verify the actual extracted runner too.
    require(os.environ.get("GITHUB_ACTIONS") == "true", "Use a clean CI runner")
    extracted = Path(os.environ["LOCALAPPDATA"]) / APP.lower()
    require(not extracted.exists(), "Extraction folder is not clean")
    subprocess.run([EXE, "--version"], check=True, timeout=120, capture_output=True)
    for src in Path("rustdesk").rglob("*"):
        if src.is_file():
            dst = extracted / src.relative_to("rustdesk")
            require(digest(src) == digest(dst), f"Extraction mismatch: {src}")
    result = subprocess.run([extracted / RUNNER.name, "--version"], check=True,
                            timeout=30, capture_output=True, text=True)
    require(os.environ["VERSION"] in result.stdout.splitlines(), "Unexpected RustDesk version")
    print("Extracted files, Flutter assets and --version OK")
    checksum = digest(EXE)
    print(f"SHA-256 {checksum}")
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
        summary.write(f"## FixIT Suporte Remoto · Windows x64 · homologação\n\n"
                      f"Versão {os.environ['VERSION']} · sem assinatura digital\n\n"
                      f"SHA-256 de `{EXE.name}` — `{checksum}`\n\n"
                      f"[Código-fonte](https://github.com/{os.environ['GITHUB_REPOSITORY']}/tree/{os.environ['GITHUB_SHA']})\n")


if __name__ == "__main__":
    main()
