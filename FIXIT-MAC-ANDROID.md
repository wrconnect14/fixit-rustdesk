# FixIT Suporte Remoto para macOS e Android

**Edição de homologação · FixIT Solutions · RustDesk 1.5.5 modificado · AGPL-3.0**

Use somente em equipamentos de teste, com atendimento solicitado e acompanhado. A instalação do LogMeIn Resolve fica fora desta edição. Os servidores públicos do RustDesk destinam-se, neste projeto, exclusivamente a testes e homologação. Esta edição não configura infraestrutura própria, senha permanente ou acesso silencioso.

## Escolha do arquivo

| Equipamento | Pacote dentro do ZIP do GitHub Actions |
| --- | --- |
| Mac com chip Apple (M1 ou posterior) | `FixIT-Suporte-macOS-aarch64.dmg` |
| Mac com processador Intel | `FixIT-Suporte-macOS-x86_64.dmg` |
| Celular ou tablet Android ARM64 (arm64-v8a) | `FixIT-Suporte-Android-arm64.apk` |

No Mac, consulte o menu Apple e selecione **Sobre Este Mac**. Confira se aparece **Chip** ou **Processador**. No Android, confira se o sistema do aparelho aceita aplicativos ARM64. O APK requer instalação. Os pacotes têm o identificador de teste `com.fixitsolutions.suporte.homologacao`.

Confira o SHA-256 do arquivo extraído com o resumo da execução. O hash do ZIP é diferente. No macOS, rode `shasum -a 256 NomeDoArquivo`. No PowerShell, use `Get-FileHash -Algorithm SHA256 -LiteralPath .\NomeDoArquivo`.

## Teste assistido

1. Confirme a solicitação e a identidade do técnico por um canal conhecido. Feche telas com dados pessoais, aplicativos bancários e notificações sensíveis. Use dados fictícios.
2. **Mac** — abra o DMG de teste somente se a política do equipamento permitir. O aplicativo tem assinatura local ad hoc, sem Developer ID ou notarização. Se o sistema bloquear a abertura, registre o aviso e interrompa o teste. Mantenha o Gatekeeper ativo. O macOS solicita permissões de gravação de tela, acessibilidade e, conforme a operação, monitoramento de entrada. Autorize apenas o necessário. Consulte a [Apple](https://support.apple.com/pt-br/102445) e o [guia do RustDesk para Mac](https://rustdesk.com/docs/en/client/mac/).
3. **Android** — instale o APK apenas em um dispositivo de homologação autorizado. Leia o aviso de segurança, inicie o serviço de compartilhamento e confirme a solicitação do Android para exibir a tela. O controle por toque depende de permissão separada de acessibilidade. Se o sistema restringir a operação, registre o alerta sem desativar as proteções. Veja o [guia do RustDesk para Android](https://rustdesk.com/docs/en/client/android/).
4. Confira a marca FixIT, o português do Brasil, o ID e a senha temporária. Compartilhe esses dados apenas com o técnico solicitado. O modo padrão do RustDesk pode permitir acesso com a senha ou com a aprovação por clique. Não pressuponha que as duas confirmações sejam cumulativas. Nunca envie a senha em capturas de tela ou registros.
5. Teste a recusa de conexão, a troca da senha temporária e uma conexão autorizada. Valide o aviso de sessão, a interrupção pelo usuário e a recusa da senha anterior. Ao terminar, encerre a sessão. No Android, pare também o serviço de compartilhamento. Feche o cliente no Mac. Revogue as permissões temporárias e verifique que o suporte não inicia ao reiniciar o aparelho.

Registre a versão do sistema, o modelo, a arquitetura, a execução, o resultado e os alertas. Homologue cada arquitetura antes de considerar distribuição externa.

## Como reproduzir

Em [Full Flutter CI](https://github.com/wrconnect14/fixit-rustdesk/actions/workflows/flutter-ci.yml), selecione **Run workflow** e escolha explicitamente a branch **fixit-macos-android**. Em **Pacotes de homologação**, use `todos` para os três pacotes, `macos` para os dois Macs ou escolha `macos-arm64`, `macos-intel` ou `android` para apenas um pacote. Confira o commit. Baixe apenas os artefatos que começam com `FixIT-Suporte-`. Os arquivos de integração Rust/Flutter são intermediários. A retenção solicitada para os pacotes é de 14 dias. O fluxo é manual e não publica releases. As compilações têm somente leitura de conteúdo.

A branch partiu de [117dfff](https://github.com/wrconnect14/fixit-rustdesk/commit/117dfff8146b00739c07c803636f9a779430d553). Para Windows, continue usando a [branch fixit-windows](https://github.com/wrconnect14/fixit-rustdesk/tree/fixit-windows) e o [guia próprio](https://github.com/wrconnect14/fixit-rustdesk/blob/fixit-windows/FIXIT.md).

### Teste automatizado da abertura do APK

Escolha `testar-apk` para verificar um pacote já compilado. Preencha o campo adicional com o ID numérico da execução na URL, dois-pontos e o SHA-256 de 64 dígitos do APK extraído. Esse campo fica vazio nas compilações normais.

O job de teste usa somente leitura de Actions para obter o artefato de uma execução manual desta branch e conferir o hash. No seletor de API, use **35** (Android 15) para a homologação habitual ou **30** (Android 11) para reproduzir a falha de tradução descrita abaixo. O teste usa um emulador limpo x86_64 com tradução ARM. Instala e abre o APK com os dados móveis e o Wi-Fi desligados. O teste procura a marca e o texto em português na tela, verifica se o serviço de suporte está inativo e fecha o aplicativo. As capturas de tela e o texto reconhecido permanecem no executor descartável. Nenhuma conexão de suporte é iniciada. A validação em um equipamento físico continua necessária.

### Resultados de homologação

O [job do Android 15](https://github.com/wrconnect14/fixit-rustdesk/actions/runs/50575089519/job/156055564980) instalou o APK, abriu a tela em português e confirmou o serviço de suporte inativo na inicialização. No [Android 11 virtual](https://github.com/wrconnect14/fixit-rustdesk/actions/runs/50575089519/job/156055565288), a instalação foi concluída e a abertura falhou com `SIGILL` em `libndk_translation.so`. O log aponta para o decodificador de instruções ARM do emulador x86_64. A compatibilidade com Android 11 em hardware ARM64 real permanece sem confirmação.

As imagens de [Apple Silicon](https://github.com/wrconnect14/fixit-rustdesk/actions/runs/50554655103) e [Intel](https://github.com/wrconnect14/fixit-rustdesk/actions/runs/50555525815) passaram por verificação de assinatura local, arquitetura, recursos, execução de `--version` e integridade do DMG. O mínimo declarado no Info.plist é macOS 12.3 no Apple Silicon e 10.14 no Intel. A interface gráfica no Mac e uma sessão de suporte completa em cada plataforma ainda exigem homologação assistida.

### Implementação

- [Perfil FixIT](.github/patches/fixit_support.diff) — o workflow aplica esse patch em cada cópia limpa de compilação. O perfil Rust recebe `FIXIT_SUPPORT=1` e define o nome, modo de entrada, idioma padrão e senha temporária com dez caracteres. Os pontos de inicialização são `src/core_main.rs`, `src/common.rs` e `src/flutter_ffi.rs`. Permanecem os fluxos originais de autenticação, consentimento e criptografia.
- **Flutter** — a página principal no Mac preserva os cartões de permissão e dispensa a sugestão de instalar o daemon. O Android abre na aba de compartilhamento, mantém chat, ajustes, aviso antifraude e a espera de 12 segundos no aviso. A versão de teste remove a opção de início durante o boot e o receptor correspondente. Nenhum dos dois pacotes registra o esquema de links do cliente oficial.
- **Recursos nativos** — o manifesto, os textos de acessibilidade, a notificação e o ID Android foram adaptados sem mudar as classes Kotlin/JNI. O Mac recebeu nomes de exibição, identificador do pacote e textos de consentimento no projeto Xcode e no Info.plist. O ícone nativo deriva do PNG aprovado. A qualidade em alta resolução é limitada pela imagem original de 256 × 256 pixels.
- [Bridge](.github/workflows/bridge.yml) e [compilação](.github/workflows/flutter-ci.yml) — o Mac Apple Silicon usa Flutter 3.44.9. Intel e Android usam Flutter 3.24.5 com a bridge gerada em 3.22.3. A etapa de dependências instala o NASM 2.16.03 com SHA-256 verificado para a biblioteca de vídeo AOM nas duas arquiteturas de Mac. Os jobs conferem a arte, a arquitetura e os metadados. O fluxo do Mac verifica assinatura, execução com `--version` e imagem de disco. O fluxo Android verifica assinatura, manifesto, biblioteca nativa, licença e recursos do APK.
- **Assinatura Android** — cada compilação gera um certificado de teste temporário no executor. A chave privada fica fora do artefato e não é reutilizada. Uma nova compilação com outra chave exige desinstalar a edição anterior, o que pode apagar os dados locais de teste. Veja a [documentação de assinatura do Android](https://developer.android.com/studio/publish/app-signing?hl=pt-br).

### Créditos e código correspondente

Esta é uma modificação do [RustDesk](https://github.com/rustdesk/rustdesk) feita para a FixIT Solutions. Permanecem os créditos e a [licença AGPL-3.0](LICENCE). Em cada pacote, `SOURCE.txt` aponta para o commit exato com os scripts de construção. No Mac, os arquivos ficam em `Contents/Resources` do aplicativo. No APK, ficam em `assets/`. Ao obter o código-fonte, inclua os submódulos com `git submodule update --init --recursive`. Mantenha acessíveis os avisos, a licença e as fontes correspondentes.
