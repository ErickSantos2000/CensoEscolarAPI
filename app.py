from helpers.application import app
from controllers.InstituicoesEnsinoController import instituicao_bp
from controllers.IndexController import index_bp
from controllers.InstituicaoEnsinoCursosController import instituicao_ensino_cursos_bp

# junto dos outros registros de Blueprint:
app.register_blueprint(instituicao_ensino_cursos_bp)
app.register_blueprint(instituicao_bp)
app.register_blueprint(index_bp)


def main(arg=[]):
    app.run(debug=True)


if __name__ == '__main__':
    main()
