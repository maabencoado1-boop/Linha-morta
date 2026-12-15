# Linha Morta — próximos passos pelo celular

Você só precisa do navegador do Android nesta etapa.

## 1. Criar o repositório
1. Abra https://github.com/new
2. Nome: `linha-morta`.
3. Escolha **Public** (necessário para o caminho gratuito mais simples do GitHub Pages em contas/plano gratuito; se preferir privado, confira as condições disponíveis na sua conta).
4. Não marque para criar README, `.gitignore` ou licença — o projeto já tem esses arquivos.
5. Toque em **Create repository**.

## 2. Enviar os arquivos
O GitHub pelo celular pode dificultar o envio de muitas pastas. Se a opção de upload não permitir preservar a estrutura, não envie o ZIP como arquivo único. Avise e eu te passo o caminho mais simples usando um editor em nuvem pelo navegador.

A estrutura na raiz do repositório precisa começar assim:
- `.github/workflows/deploy.yml`
- `apps/web/...`
- `apps/api/...`
- `docs/...`
- `README.md`

## 3. Ativar publicação
Depois que os arquivos estiverem no repositório:
1. Abra **Settings → Pages**.
2. Em **Build and deployment**, escolha **GitHub Actions**.
3. Abra a aba **Actions** e aguarde `Deploy Linha Morta Web` concluir.
4. O GitHub mostrará o endereço público do jogo.

## 4. Instalar no Android
Abra o endereço publicado no Chrome → menu ⋮ → **Instalar app** ou **Adicionar à tela inicial**.

Nunca envie sua senha, códigos de autenticação ou tokens para o chat. Se alguma tela pedir segredo de conta, faça essa etapa diretamente no GitHub.
