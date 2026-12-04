from helpers.application import app
from controllers.InstituicoesEnsinoController import instituicao_bp
from controllers.IndexController import index_bp

app.register_blueprint(instituicao_bp)
app.register_blueprint(index_bp)


def main(arg=[]):
    app.run(debug=True)


if __name__ == '__main__':
    main()
