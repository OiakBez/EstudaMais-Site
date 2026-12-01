# EstudaMais — Site oficial

Site institucional do aplicativo EstudaMais, desenvolvido com Python (Flask), HTML, CSS e JavaScript.

## Recursos

- Landing page responsiva com apresentação do aplicativo.
- Página de downloads em `/download`.
- Consulta automática dos GitHub Releases de um repositório público.
- Exibição apenas de lançamentos que tenham pelo menos um arquivo `.apk` anexado.
- Informações de versão, data, notas, tamanho do APK e link direto de download.
- Filtros para versões estáveis e pré-lançamentos.
- Página inicial de privacidade e rota de saúde em `/health`.
- Sem banco de dados ou dependências JavaScript externas.

## 1. Requisitos

- Python 3.10 ou superior.
- Internet para consultar a API pública do GitHub e carregar as fontes externas.

## 2. Executar no Windows

Abra o PowerShell na pasta do projeto:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Configure o repositório de Releases (troque pelo nome real do repositório que contém os APKs):

```powershell
$env:GITHUB_REPOSITORY = "SEU_USUARIO/EstudaMais-Android"
```

Inicie o site:

```powershell
py app.py
```

Acesse:

- `http://127.0.0.1:5000/` — página inicial.
- `http://127.0.0.1:5000/download` — versões disponíveis.
- `http://127.0.0.1:5000/privacidade` — página de privacidade.
- `http://127.0.0.1:5000/health` — verificação do servidor.

## 3. Como publicar uma nova versão do aplicativo

1. Abra o repositório GitHub que contém o código do aplicativo Android.
2. Entre em **Releases** e selecione **Draft a new release**.
3. Crie uma tag, por exemplo `v1.0.0`.
4. Informe o título e as notas da versão.
5. Anexe o APK de produção assinado, por exemplo `EstudaMais-v1.0.0.apk`.
6. Publique o Release.

A página `/download` consulta os Releases públicos do GitHub e passa a exibir o APK automaticamente. Não é necessário editar o HTML a cada atualização. A consulta fica em cache por cinco minutos.

**Importante:** anexe somente APKs de produção assinados com a chave de lançamento que será preservada para futuras atualizações. Não publique arquivos de chave, senhas ou keystores no repositório.

## 4. Publicar no Render

Este projeto usa Flask e precisa de um serviço que execute Python. Uma hospedagem exclusivamente estática, como um deploy estático comum no Netlify, não executa o backend Flask.

1. Envie este projeto para um repositório GitHub próprio.
2. No Render, crie um **New → Web Service** e conecte o repositório.
3. O arquivo `render.yaml` define o comando de instalação e inicialização. Se configurar manualmente, use:
   - **Build Command:** `pip install -r requirements.txt gunicorn`
   - **Start Command:** `gunicorn app:app`
4. Em **Environment**, crie a variável `GITHUB_REPOSITORY` com o valor do repositório de Releases, no formato `usuario/repositorio`.
5. Publique o serviço e associe um domínio próprio, caso tenha um.

## 5. Organização do projeto

```text
EstudaMais-Site/
├── app.py
├── website/
│   ├── __init__.py
│   ├── github_releases.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── download.html
│   │   ├── privacy.html
│   │   └── 404.html
│   └── static/
│       ├── css/style.css
│       ├── js/main.js
│       ├── js/downloads.js
│       └── img/logo-estudamais.webp
├── requirements.txt
├── render.yaml
└── README.md
```

## 6. Antes de divulgar publicamente

- Configure o repositório real em `GITHUB_REPOSITORY`.
- Revise e complete a página de privacidade com um contato válido.
- Teste o download em diferentes aparelhos Android.
- Use HTTPS no domínio publicado.
- Preserve a chave de assinatura do APK em local seguro.
- Informe claramente a versão mínima do Android e as permissões solicitadas pelo aplicativo.
