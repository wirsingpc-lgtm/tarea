from app.services.usuario_service import UsuarioService
from app.repository.usuario_repository import UsuarioRepository

service = UsuarioService()
repo = UsuarioRepository()

usuario = service.crear_usuario("Brandon")
repo.guardar(usuario)