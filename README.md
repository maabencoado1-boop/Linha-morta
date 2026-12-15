# Linha Morta — protótipo jogável inicial

Projeto em português brasileiro para a experiência narrativa de investigação em Santa Bruma. Esta entrega é um **MVP de interface e fluxo local**, não o jogo completo.

## O que já funciona
- Interface de mensagens responsiva para celular e desktop.
- Oito conversas/contatos iniciais do universo.
- Envio local de mensagens e respostas roteirizadas demonstrativas.
- Caderno de evidências com criação e exclusão de registros.
- Pesquisa de contatos, perfil e estatísticas locais.
- Salvamento de mensagens e pistas no `localStorage` do navegador.
- Estrutura PWA e workflow para publicação gratuita no GitHub Pages.

## O que ainda não está implementado
- IA real por personagem, memória autônoma e conversas espontâneas entre personagens.
- Backend de produção, banco de dados, login, sincronização entre aparelhos e proteção de conta.
- Notificações push, chamadas, anexos reais, grupos dinâmicos e eventos em tempo real.
- Minigames e exploração 3D.
- Aplicativos nativos publicados nas lojas Android/iOS.

As respostas atuais são roteiros fixos de demonstração. O progresso fica apenas no navegador/aparelho atual e pode ser perdido se os dados do navegador forem apagados.

## Publicar gratuitamente pelo GitHub Pages
1. Crie um repositório chamado **linha-morta** na sua conta GitHub.
2. Envie o conteúdo desta pasta para a raiz do repositório (não envie o ZIP como um único arquivo).
3. Em **Settings → Pages → Build and deployment**, selecione **GitHub Actions**.
4. Na aba **Actions**, aguarde o workflow `Deploy Linha Morta Web` terminar.
5. O endereço será `https://SEU-USUARIO.github.io/linha-morta/`.

O workflow já está incluído em `.github/workflows/deploy.yml`. Se o repositório tiver outro nome, ajuste `base` em `apps/web/vite.config.ts`, `start_url`, `scope` em `manifest.webmanifest` e `BASE` em `sw.js`.

## Instalar no Android
Depois da publicação, abra o endereço no Chrome do Android, toque no menu ⋮ e escolha **Instalar app** ou **Adicionar à tela inicial** (o texto pode variar). A versão web pode ser instalada como PWA; isso não equivale a um APK publicado na Play Store.

## Desenvolvimento
Requisitos: Node.js 20+.

```bash
cd apps/web
npm install
npm run dev
```

A API FastAPI em `apps/api` é apenas um esqueleto de health check e ainda não é usada pelo frontend.

## Custo e limites
O código e a publicação web pelo GitHub Pages podem ser mantidos em plano gratuito, sujeitos às cotas e regras atuais do GitHub. Serviços de IA, backend sempre ativo, notificações e lojas podem exigir custos; não há promessa de IA ilimitada ou de publicação gratuita nas lojas.
