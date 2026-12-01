"""Aplicação web do EstudaMais."""

import os
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

from flask import Flask, render_template

from website.github_releases import ReleaseFetchError, get_releases


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["GITHUB_REPOSITORY"] = os.getenv("GITHUB_REPOSITORY", "").strip()

    @app.context_processor
    def inject_globals():
        return {"current_year": datetime.now(timezone.utc).year}

    @app.get("/")
    def home():
        return render_template("index.html", page_title="EstudaMais | Sua evolução em cada estudo")

    @app.get("/download")
    def download():
        repository = app.config["GITHUB_REPOSITORY"]
        releases = []
        release_error = None
        if repository:
            try:
                releases = get_releases(repository)
            except ReleaseFetchError as exc:
                release_error = str(exc)

        return render_template(
            "download.html",
            page_title="Baixar EstudaMais",
            releases=releases,
            release_error=release_error,
            repository_configured=bool(repository),
        )

    @app.get("/privacidade")
    def privacy():
        return render_template("privacy.html", page_title="Privacidade | EstudaMais")

    @app.get("/health")
    def health():
        return {"status": "ok", "service": "estudamais-site"}

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html", page_title="Página não encontrada"), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=True)
