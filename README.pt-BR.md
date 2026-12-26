<h1 align="center">GarlicTransfer iOS</h1>

<p align="center">
  <strong>Gerenciamento de saves do PS5 para iPhone e iPad.</strong><br>
  Baixe, organize, descriptografe, criptografe, reassine e transfira seus saves.
</p>

> [!IMPORTANT]
> **Este repositório está arquivado.**
>
> Olá a todos, estou me afastando da manutenção da versão de GarlicTransfer para iOS e arquivando o repositório. Coloquei jailbreak na minha própria PS5, então este projeto não me interessa mais. Continuarei por aqui, mas não vou mais compilar nem lançar o app para iOS.
>
> O IPA final verificado é a versão **0.4.30, build 587**, da [execução #64 do Actions](https://github.com/jxzvyy/GarlicTransfer-iOS/actions/runs/51930207036). Você pode baixá-lo no [pré-lançamento final](https://github.com/jxzvyy/GarlicTransfer-iOS/releases/tag/v0.4.30-beta.1). O arquivo tem assinatura ad hoc, então assine novamente antes de instalar.
>
> Deixei o [.github/MAINTAINER_GUIDE.md](https://github.com/jxzvyy/GarlicTransfer-iOS/blob/developer/.github/MAINTAINER_GUIDE.md) no branch `developer` para que qualquer pessoa possa continuar o projeto. Obrigado por toda a ajuda e paciência. Fico à disposição para responder perguntas quando estiver por aqui, mas não vou mais manter essa versão.

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/v/release/jxzvyy/GarlicTransfer-ios?style=flat" alt="Release"></a>
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/downloads/jxzvyy/GarlicTransfer-ios/total?style=flat&amp;color=brightgreen" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/iOS%20%2F%20iPadOS-17%2B-3478F6?style=flat" alt="iOS and iPadOS 17+">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/jxzvyy/GarlicTransfer-ios?style=flat&amp;color=blueviolet" alt="License"></a>
</p>

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/badge/Download-IPA-24292f?style=for-the-badge" alt="Download IPA from Releases"></a>
  <a href="https://garlicsaves.com"><img src="https://img.shields.io/badge/GarlicSaves-Website-475569?style=for-the-badge" alt="GarlicSaves"></a>
</p>

<p align="center">
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=feather"><img src="https://img.shields.io/badge/Feather-Add%20Source-3478F6?style=flat-square" alt="Add source to Feather"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=sidestore"><img src="https://img.shields.io/badge/SideStore-Add%20Source-6854D9?style=flat-square" alt="Add source to SideStore"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=altstore"><img src="https://img.shields.io/badge/AltStore%20Classic-Add%20Source-198754?style=flat-square" alt="Add source to AltStore Classic"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=livecontainer"><img src="https://img.shields.io/badge/LiveContainer-Add%20Source-475569?style=flat-square" alt="Add source to LiveContainer"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/G3D32BVGRW"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support jxzvyy on Ko-fi"></a>
</p>

<p align="center">
  <a href="#installation">Instalação</a> · <a href="#features">Recursos</a> · <a href="#getting-started">Primeiros passos</a> · <a href="#credits">Créditos</a>
  <br>
  <sub><a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.zh-CN.md">简体中文</a></sub>
</p>

<a id="features"></a>
## Recursos

| Recurso | Descrição |
| --- | --- |
| **Transferências do PS5** | Encontre e pareie seu PS5, baixe saves originais e envie saves compatíveis. |
| **Processamento de saves** | Descriptografe, criptografe e reassine saves usando serviços autorizados. |
| **Biblioteca de saves** | Organize saves, importe e exporte arquivos ZIP, edite saves descriptografados no Arquivos e mantenha os backups originais. |
| **Contas PSN** | Detecte perfis, salve IDs de conta e escolha a conta de destino. |
| **ReRegion** | Prepare saves para IDs de título PPSA diferentes. |
| **Worker JB local (experimental)** | Use um PS5 desbloqueado compatível para processar saves ou obter chaves de transferência. |
| **Personalização** | Skins, fontes, aparência e modo de privacidade. |
| **Atualizações e atividade** | Verifique atualizações, gerencie a fila, consulte logs e diagnósticos. |

<a id="installation"></a>
## Instalação

> [!WARNING]
> **Requisitos de firmware e rede do PS5**
>
> A transferência de dados do PS5 funciona nos firmwares **14.40** e **14.42**, inclusive quando o bloqueio DNS de atualizações da PlayStation está ativado.
>
> Se você usa bloqueio por DNS:
>
> - **Permita:** `fus01.ps5.update.playstation.net`
> - **Mantenha bloqueado:** `dXX01.ps5.update.playstation.net` (URL de download do firmware)
>
> Não atualize outro console desbloqueado usado como worker apenas para atender a esses requisitos.

### Requisitos

- iPhone ou iPad com iOS ou iPadOS 17 ou posterior.
- Um PS5 compatível na mesma rede local, por Wi-Fi ou Ethernet.
- Uma conta GarlicSaves com a autorização necessária para usar serviços remotos.
- Um aplicativo de assinatura confiável, como [SideStore](https://sidestore.io/), [AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) ou [Sideloadly](https://sideloadly.io/).

O console de transferência não precisa ser desbloqueado. O worker local experimental requer um PS5 desbloqueado compatível.

### Instalação manual

1. Baixe o IPA em [Releases](https://github.com/jxzvyy/GarlicTransfer-ios/releases).
2. Assine e instale usando o método de assinatura de sua preferência.
3. Abra GarlicTransfer e permita o acesso à rede local.

O IPA precisa de uma assinatura válida para o dispositivo. Ao atualizar, preserve os dados do aplicativo para manter seus saves e configurações.

### Fontes para instalação alternativa

Use os botões no início da página para adicionar a fonte pelo [AltDirect](https://github.com/StikDebug/altdirect) ou copie a URL abaixo para um aplicativo compatível:

```text
https://github.com/jxzvyy/GarlicTransfer-ios/releases/latest/download/sideload-source.json
```

A fonte lista lançamentos estáveis publicados. A compatibilidade com ESign, KSign, Scarlet, LiveContainer e outros aplicativos pode variar.

**AltStore PAL:** não é compatível. Esta fonte é destinada ao AltStore Classic e a aplicativos de assinatura compatíveis.

<a id="getting-started"></a>
## Primeiros passos

### 1. Conectar e autorizar

Encontre o PS5 ou digite seu endereço IP. Siga as instruções de pareamento no console.

Abra **Settings → Oracle** e autorize o GarlicSaves usando sua conta e o código de aprovação exibido.

O processamento local e o Oracle de transferência podem ser configurados separadamente.

### 2. Baixar saves

Abra **Download Saves**, escolha os saves para backup e siga as instruções do PS5. Encerre a sessão após concluir o download.

Os saves originais ficam na biblioteca e podem ser acessados pelo Arquivos. Também é possível salvar perfis PSN sem baixar saves.

### 3. Processar saves

Em **Saves**, escolha uma operação:

- **Decrypt:** descriptografa um save criptografado para edição.
- **Encrypt:** criptografa um save descriptografado para a conta PSN de destino.
- **Resign:** reassina um save criptografado compatível para outra conta.

> [!TIP]
> Você **não** precisa reassinar um save depois de criptografá-lo com o ID da sua conta PSN.

Importe arquivos compatíveis ou selecione saves existentes, escolha a conta PSN de destino quando necessário e inicie a fila em **Activity**. Edite saves descriptografados pelo Arquivos.

As tarefas GarlicSaves compatíveis são agrupadas automaticamente, com até 20 saves por lote. Tarefas do worker local são processadas individualmente.

| Limites de processamento | Máximo |
| --- | --- |
| Entrada de processamento remoto | 1 GiB |
| Entrada do worker JB local | 80 MiB |

Entradas remotas acima de 80 MiB são enviadas em partes. Servidores podem impor limites menores.

#### Fila remota

A disponibilidade do processamento GarlicSaves depende da capacidade do servidor e do acesso da sua conta.

Gerencie tarefas e retome filas interrompidas em **Activity**. Tarefas aceitas e saves locais são preservados para recuperação.

### 4. Enviar saves

Consulte os [requisitos de firmware e rede](#installation) antes de transferir.

Abra **Upload Saves** e escolha saves criptografados ou reassinados compatíveis com a conta de destino, ou backups originais elegíveis da mesma sessão de download.

Também é possível importar imagens PS5 criptografadas ou ZIPs criptografados diretamente (até 80 MiB por imagem). A importação direta preserva os dados criptografados, mas não verifica a conta nem o título e não reassina os saves. Confirme a propriedade e a compatibilidade antes do envio.

Revise o título e a conta de destino e siga as instruções do PS5 em **Settings → System → System Software → Data Transfer**. Mantenha o GarlicTransfer aberto até o final.

> **Importante:** o envio pode sobrescrever ou excluir saves no console. Mantenha backups e confira o resultado dentro do jogo antes de apagar os originais.

## ReRegion

Escolha um save descriptografado, o ID PPSA de destino e a conta de destino. O aplicativo cria um espaço de trabalho separado e coloca a criptografia na fila, preservando o original.

O método padrão altera os metadados regionais e mantém a keystone de origem. Você pode fornecer uma amostra ou keystone de destino se necessário.

A compatibilidade do ReRegion varia conforme o jogo e não garante a conversão de todos os títulos.

## Recursos experimentais

<details>
<summary><strong>Configuração e compatibilidade do worker JB local</strong></summary>

O [worker do servidor GarlicSaves](https://github.com/earthonion/garlic-worker) (`garlic-worker-ps5.elf`) não é o auxiliar local. GarlicTransfer iOS inclui o [auxiliar local GarlicTransfer](https://github.com/earthonion/GarlicTransfer/tree/dad7aa1d01efaa408ffa85910e44985a1c5a0b11/poc/local_worker) (`garlic-local-worker.elf`). Carregar apenas o worker do servidor não permite descobrir o backend local. O worker voluntário oficial permanece inalterado.

1. Inicie um carregador ELF em seu PS5 desbloqueado compatível.
2. Abra **Configure JB Worker**, encontre o console ou digite seu IP e firmware e selecione **Connect directly by IP**.
3. Ative a implantação automática e escolha **Start local helper**. O aplicativo implanta o auxiliar integrado se a conexão com o worker for recusada.
4. Execute os diagnósticos JB novamente. TCP 9023 verifica o protocolo do worker e TCP 9022 e 9024 verificam o Oracle e o desligamento.

Se TCP 9021 (ou a porta do carregador configurada) responder mas TCP 9023 não for verificado, o carregador está acessível, mas o auxiliar correto não foi confirmado. Os diagnósticos não enviam executáveis. Exporte o relatório de diagnóstico com o resultado da inicialização caso o auxiliar falhe.

**Local save processing** controla descriptografar, criptografar e reassinar. **Local transfer Oracle** controla o pareamento e a derivação de chaves para transferências. Desativar o Oracle local usa chaves do GarlicSaves autorizado sem desativar o processamento local.

No firmware 5.50, estão verificados a descriptografia e a reassinatura locais, além do envio para um PS5 com firmware oficial usando chaves GarlicSaves. A derivação local de chaves e a criptografia CoW não estão verificadas. Não ocorre troca automática para o serviço remoto.

</details>

## Compatibilidade e privacidade

- Nem todos os modelos, firmwares e jogos estão verificados. Recursos experimentais podem ter restrições.
- Mantenha o aplicativo aberto durante as transferências. O iOS limita a execução em segundo plano.
- **Privacy Mode** oculta informações sensíveis compatíveis na interface e nos relatórios, mas não criptografa saves nem protege telas externas.
- Excluir um save local não exclui a cópia no PS5, os arquivos exportados nem cancela tarefas remotas.
- Os logs de Activity são mantidos por três horas por padrão, com a opção **Keep Forever**. Saves, histórico de envio e recuperação de fila são gerenciados separadamente.

[Política de Privacidade](PRIVACY.md) · [Termos de Uso](TERMS.md) · [Segurança](SECURITY.md) · [Avisos de terceiros](THIRD_PARTY_NOTICES.md)

## Suporte

Relate erros em [GitHub Issues](https://github.com/jxzvyy/GarlicTransfer-ios/issues). Informe a versão do app, o sistema do dispositivo, o firmware do PS5, a operação e os logs relevantes com dados privados removidos.

Não compartilhe credenciais, IDs de conta ou console nem endereços IP. Relate vulnerabilidades em particular por meio de [SECURITY.md](SECURITY.md).

<a id="credits"></a>
## Créditos

- [GarlicSaves](https://garlicsaves.com) — Serviço e API de processamento de saves.
- [GarlicTransfer](https://github.com/earthonion/GarlicTransfer) — Projeto original de earthonion e colaboradores.
- [GarlicTransfer iOS](https://github.com/jxzvyy/GarlicTransfer-ios) — Versão para iOS e iPadOS por jxzvyy.
- [GarlicTransfer Enhanced](https://github.com/Rival99900/GarlicTransferEnhanced) — Inspiração adicional para o projeto e distribuição.
- [ReRegion Web](https://github.com/m2k7m/re-region-web) — Inspiração para o fluxo ReRegion.
- [PlayStation-Titles](https://github.com/andshrew/PlayStation-Titles) — Metadados de títulos PS5.

## Licença

GarlicTransfer iOS é licenciado sob [GPL-3.0](LICENSE). Os componentes incluídos mantêm suas próprias licenças e avisos. Consulte [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Capas de jogos, ilustrações, logotipos e marcas pertencem aos seus proprietários. GarlicTransfer iOS é um projeto comunitário não oficial, sem vínculo com a Sony Interactive Entertainment.

<details>
<summary><strong>Compilar a partir do código-fonte</strong></summary>

O projeto utiliza SwiftUI e um pacote Swift com lógica compartilhada de protocolos, arquivos, contas e filas.

| Caminho | Função |
| --- | --- |
| `App/` | Aplicativo iOS, transporte nativo e telas SwiftUI |
| `Sources/GarlicCore/` | Biblioteca Swift de protocolos e processamento |
| `Tests/GarlicCoreTests/` | Testes automatizados |
| `Scripts/` | Geração de recursos |
| `project.yml` | Projeto XcodeGen |
| `.github/` | Modelos de issues e metadados de contribuição |

Em macOS com Xcode e XcodeGen compatíveis:

```sh
swift test
brew install xcodegen
swift Scripts/GenerateAppIcon.swift
xcodegen generate
xcodebuild -project GarlicTransferIOS.xcodeproj -scheme GarlicTransferIOS \
  -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO ARCHS=arm64 build
```

Os scripts de compilação incluem o auxiliar local GPL e verificam seu SHA-256. Licenças e avisos estão incluídos. O comando acima compila sem assinatura.

A integração inicial coloca o iOS ao lado das versões desktop e Android. Alterações independentes precisam de revisão antes de afirmar a sincronização com o projeto original.

</details>
