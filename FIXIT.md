# FixIT Suporte Remoto

**Homologação em Windows x64** · FixIT Solutions · 19/12/2026
Cliente portátil derivado do RustDesk 1.5.5. O objetivo é receber o primeiro atendimento solicitado pelo usuário. O programa não instala o LogMeIn Resolve. Qualquer instalação posterior exige autorização própria.

## Como obter e verificar a compilação

1. Abra [Full Flutter CI](https://github.com/wrconnect14/fixit-rustdesk/actions/workflows/flutter-ci.yml). Para gerar outra compilação, escolha **Run workflow** e confirme **fixit-windows** no seletor de branch. O seletor abre na branch padrão.
2. Confira o commit na execução e baixe **FixIT-Suporte-Windows-x64**. As saídas intermediárias da bridge e da DLL não são o aplicativo.
3. Extraia **FixIT-Suporte.exe** do ZIP e compare o resultado do comando abaixo com o SHA-256 do EXE no resumo da execução. O hash do ZIP é diferente.
4. Abra o arquivo em uma máquina de testes com conta de usuário padrão. A edição de homologação não tem assinatura Authenticode. Se o Windows bloquear a execução, interrompa o teste e registre o alerta sem alterar as proteções.

```powershell
Get-FileHash -LiteralPath .\FixIT-Suporte.exe -Algorithm SHA256
```

O [acionamento manual pelo GitHub](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) usa uma sessão existente com permissão de escrita. O token de execução tem apenas leitura de conteúdo. Não é necessário conceder ao Codespaces direitos adicionais de Actions nem inserir um token no projeto.

## Uso assistido

O aplicativo inicia em português do Brasil e apresenta ID, senha de uso único, status e o botão de saída. O usuário deve conferir a identidade do técnico em um canal conhecido antes de compartilhar os dados. A senha pode autorizar a conexão por si só. O modo original do RustDesk também permite aceitar por clique. Não há exigência combinada de senha e clique. Para interromper o atendimento, encerre a conexão e saia do cliente.

A senha temporária de dez caracteres é gerada pelo RustDesk. Não predefina senha, não registre IDs ou senhas em logs e não aceite solicitações de terceiros. Elevação depende do fluxo nativo autorizado do Windows. Não habilitamos instalação permanente, acesso oculto ou elevação antecipada.

O arquivo único extrai o cliente e as bibliotecas em `%LOCALAPPDATA%\fixit suporte remoto`. Configurações e logs do usuário podem persistir após a saída. Nenhum servidor próprio, chave particular ou credencial foi incorporado. Use os [servidores públicos apenas para demonstração e testes](https://github.com/rustdesk/rustdesk/issues/16372), sem dados reais de clientes. Não publique esta edição como versão de produção.

## Alterações e pontos de verificação

A base original da branch é `7e4f03952b6a94a96690de212b2e7c5411bd232f`. A personalização recebida estava em `1eaa51c7e163fe1a407488c496e9c6683a0040f5`. O submódulo `libs/hbb_common` permanece em `4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae`.

| Arquivo ou área | Comportamento e motivo |
| --- | --- |
| `res/icon.ico`, `res/tray-icon.ico`, `res/icon.png`, `flutter/windows/runner/resources/app_icon.ico` e `Runner.rc` | Mantêm os recursos aprovados e o nome comercial do runner. O ICO extra na raiz é uma cópia preexistente e não é a fonte de recursos do empacotador. |
| `flutter/assets/` | O manifesto do Flutter já inclui a pasta. `common.dart` usa `icon.png` e escolhe `logo_light.png` ou `logo_dark.png`, com `logo.png` como alternativa. As quatro imagens são idênticas nesta edição. |
| `src/core_main.rs` | Na compilação Flutter para Windows x64 com `FIXIT_SUPPORT=1`, aplica o nome da FixIT antes do bootstrap, o idioma inicial, o modo de recebimento, a restrição de instalação e o uso exclusivo da senha temporária. O nome separa o perfil do RustDesk comum. O modo de recebimento simplifica a interface e não é um bloqueio de rede. |
| `flutter/lib/desktop/pages/desktop_home_page.dart` | Exibe aviso de homologação, orientação de consentimento e link para o código-fonte no perfil FixIT. Preserva os controles nativos e o crédito ao RustDesk. |
| `libs/portable/Cargo.toml` | Define os metadados externos via winres, inclusive o nome original do arquivo. Mantém o copyright da Purslane. |
| `.github/workflows/flutter-ci.yml` e `flutter-build.yml` | O primeiro já permitia disparo manual. O segundo limita a homologação à branch de desenvolvimento, verifica downloads, usa o empacotador original e envia só o EXE no artefato final. Sem release, serviço de assinatura ou publicação de atualização. |
| `.github/workflows/bridge.yml` e `third-party-RustDeskTempTopMostWindow.yml` | Reduzem a geração de código à bridge consumida pelo Windows x64 e exigem as saídas intermediárias. O auxiliar exige entradas explícitas. O host Ubuntu gera código, sem produzir um cliente Linux. |
| `libs/portable/verify_fixit.py` | No runner Windows limpo, confere PE32+ AMD64, descrição, produto, copyright, sete tamanhos do ícone, quatro PNGs, bibliotecas, extração, hashes, licença e resposta a `--version`. Uma falha interrompe o upload final. |

O fluxo usa Flutter 3.24.5, Rust 1.75, LLVM 15.0.6, bridge 1.80.1 gerada com Flutter 3.22.3 e vcpkg `9e593bb18ea69cc5095e012465dcd675a822ed0d` com `x64-windows-static`. Os argumentos `--portable --flutter --skip-portable-pack --hwcodec --vram` deixam o empacotamento para depois da inclusão das dependências. O executável interno passa a se chamar `FixIT Suporte Remoto.exe` para que a extração e a identificação do processo correspondam ao nome do cliente.

## Homologação assistida antes de qualquer distribuição

- Conferir em Windows x64 com perfil limpo a janela em português, o logotipo em ambos os temas, o ícone, o aviso, o crédito, a geração de ID e a renovação da senha. Evitar capturas com identificadores ou credenciais.
- Usar duas máquinas de laboratório com consentimento. Confirmar recusa de solicitação desconhecida, invalidação da senha renovada, conexão autorizada, indicação de conexão segura e encerramento pelo usuário local.
- Recusar a elevação no UAC e verificar que o controle permanece sem privilégios. Em outro teste autorizado, aceitar e conferir o fluxo elevado. Sair e verificar que nenhum serviço permanente da FixIT foi criado.
- Registrar versão, commit, SHA-256, Windows, resultado e responsável. O teste de versão automatizado não cobre conexão entre dois computadores, interação com o UAC ou validação visual.

## Código e licença

Modificações da FixIT Solutions sobre RustDesk, sob a [GNU AGPL versão 3](LICENCE). Os créditos e avisos originais permanecem no projeto. O portátil inclui `LICENCE` e `SOURCE.txt` com o endereço do commit compilado. Para recuperar a fonte correspondente, faça checkout desse commit e execute `git submodule update --init --recursive`. Os workflows do mesmo commit contêm as etapas de preparação e compilação. Preserve a fonte correspondente e os avisos junto de qualquer distribuição autorizada.
