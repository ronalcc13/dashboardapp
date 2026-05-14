from .extensions import appbuilder
from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.forms import DynamicForm
from flask_wtf.file import FileField
from markupsafe import Markup
from wtforms.validators import DataRequired, Length, NumberRange, Optional
from flask import request, current_app
from werkzeug.utils import secure_filename
import os


from .models import Categoria, Producto
EXTENSIONES_PERMITIDAS = {"png", "jpg", "jpeg", "gif", "webp"}
def archivo_permitido(nombre):
    return "." in nombre and nombre.rsplit(".", 1)[1].lower() in EXTENSIONES_PERMITIDAS
def guardar_imagen_producto(item):
    archivo = request.files.get("imagen")

    if archivo and archivo.filename:
        nombre = secure_filename(archivo.filename)

        carpeta = os.path.join(current_app.root_path, "static/uploads")
        os.makedirs(carpeta, exist_ok=True)

        ruta = os.path.join(carpeta, nombre)
        archivo.save(ruta)

        item.imagen = nombre
def formatear_imagen(valor):
    if not valor:
        return Markup("Sin imagen")

    return Markup(
        f'<img src="/static/uploads/{valor}" width="70" style="border-radius:5px;">'
    )
# class CategoriaForm(DynamicForm):
#     imagen = FileField("Imagen")    
class CategoriaModelView(ModelView):
    datamodel = SQLAInterface(Categoria)

    label_columns = {
        "nombre": "Nombre",
        "descripcion": "Descripción",
        "imagen": "Imagen",
        "estado": "Estado",
        "creado_en": "Creado en",
        "actualizado_en": "Actualizado en",
    }

    list_columns = ["nombre", "descripcion", "estado", "imagen", "creado_en"]
    add_columns = ["nombre", "descripcion", "imagen", "estado"]
    edit_columns = ["nombre", "descripcion", "imagen", "estado"]
    show_columns = ["nombre", "descripcion", "imagen", "estado", "creado_en", "actualizado_en"]
    # add_form = CategoriaForm
    # edit_form = CategoriaForm
    def _imagen_formatter(self, value):
        if not value:
            return ""
        return Markup(f'<img src="/static/uploads/{value}" width="80">')

    formatters_columns = {
        "imagen": lambda v: Markup(
            f'<img src="/static/uploads/{v}" width="80">'
        ) if v else ""
    }
    
class ProductoModelView(ModelView):
    datamodel = SQLAInterface(Producto)

    list_columns = ["nombre", "precio", "imagen", "categoria", "estado"]

    add_columns = [
        "nombre",
        "descripcion",
        "precio",
        "categoria_id",
        "imagen",
        "estado",
    ]

    edit_columns = add_columns

    show_columns = [
        "nombre",
        "descripcion",
        "precio",
        "imagen",
        "estado",
        "creado_en",
        "actualizado_en",
    ]

    formatters_columns = {
        "imagen": formatear_imagen
    }

    add_form_extra_fields = {
        "imagen": FileField("Imagen")
    }

    edit_form_extra_fields = {
        "imagen": FileField("Imagen")
    }

    def pre_add(self, item):
        guardar_imagen_producto(item)

    def pre_update(self, item):
        guardar_imagen_producto(item)
        
appbuilder.add_view(
        CategoriaModelView,
        "Categorias",
        icon="fa-info",
        category="Configuraciones",
        category_icon="fa-info"
    )
    
appbuilder.add_view(
        ProductoModelView,
        "Productos",
        icon="fa-info",
        category="Configuraciones",
        category_icon="fa-info"
    )