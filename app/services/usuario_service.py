from app.models.usuario import Usuario

class UsuarioService:
    def crear_usuario(self, nombre):
        return Usuario(nombre)