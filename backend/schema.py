# schema.py
import graphene
from graphene_sqlalchemy import SQLAlchemyObjectType
from models import Area, Oficina, Empleado, db

# -------------------------------
# Tipos GraphQL
# -------------------------------
class AreaType(SQLAlchemyObjectType):
    class Meta:
        model = Area

class OficinaType(SQLAlchemyObjectType):
    class Meta:
        model = Oficina

class EmpleadoType(SQLAlchemyObjectType):
    class Meta:
        model = Empleado

# -------------------------------
# Queries (GET)
# -------------------------------
class Query(graphene.ObjectType):
    all_areas = graphene.List(AreaType)
    area_by_id = graphene.Field(AreaType, id=graphene.Int(required=True))

    all_oficinas = graphene.List(OficinaType)
    oficina_by_id = graphene.Field(OficinaType, id=graphene.Int(required=True))

    all_empleados = graphene.List(EmpleadoType)
    empleado_by_id = graphene.Field(EmpleadoType, id=graphene.Int(required=True))

    def resolve_all_areas(self, info):
        return Area.query.all()

    def resolve_area_by_id(self, info, id):
        return Area.query.get(id)

    def resolve_all_oficinas(self, info):
        return Oficina.query.all()

    def resolve_oficina_by_id(self, info, id):
        return Oficina.query.get(id)

    def resolve_all_empleados(self, info):
        return Empleado.query.all()

    def resolve_empleado_by_id(self, info, id):
        return Empleado.query.get(id)

# -------------------------------
# Mutations (POST, PUT, DELETE)
# -------------------------------

# Área
class CreateArea(graphene.Mutation):
    class Arguments:
        nombre = graphene.String(required=True)

    area = graphene.Field(lambda: AreaType)

    def mutate(self, info, nombre):
        nueva_area = Area(nombre=nombre)
        db.session.add(nueva_area)
        db.session.commit()
        return CreateArea(area=nueva_area)

class UpdateArea(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
        nombre = graphene.String(required=True)

    area = graphene.Field(lambda: AreaType)

    def mutate(self, info, id, nombre):
        area = Area.query.get(id)
        if area:
            area.nombre = nombre
            db.session.commit()
        return UpdateArea(area=area)

class DeleteArea(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        area = Area.query.get(id)
        if area:
            db.session.delete(area)
            db.session.commit()
            return DeleteArea(ok=True)
        return DeleteArea(ok=False)

# Oficina
class CreateOficina(graphene.Mutation):
    class Arguments:
        codigo = graphene.String(required=True)
        area_id = graphene.Int(required=True)

    oficina = graphene.Field(lambda: OficinaType)

    def mutate(self, info, codigo, area_id):
        nueva_oficina = Oficina(codigo=codigo, area_id=area_id)
        db.session.add(nueva_oficina)
        db.session.commit()
        return CreateOficina(oficina=nueva_oficina)

class UpdateOficina(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
        codigo = graphene.String(required=True)
        area_id = graphene.Int(required=True)

    oficina = graphene.Field(lambda: OficinaType)

    def mutate(self, info, id, codigo, area_id):
        oficina = Oficina.query.get(id)
        if oficina:
            oficina.codigo = codigo
            oficina.area_id = area_id
            db.session.commit()
        return UpdateOficina(oficina=oficina)

class DeleteOficina(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        oficina = Oficina.query.get(id)
        if oficina:
            db.session.delete(oficina)
            db.session.commit()
            return DeleteOficina(ok=True)
        return DeleteOficina(ok=False)

# Empleado
class CreateEmpleado(graphene.Mutation):
    class Arguments:
        documento_identificacion = graphene.String(required=True)
        tipo_empleado = graphene.String(required=True)
        tipo_profesor = graphene.String()
        area_id = graphene.Int(required=True)
        oficina_id = graphene.Int(required=True)

    empleado = graphene.Field(lambda: EmpleadoType)

    def mutate(self, info, documento_identificacion, tipo_empleado, area_id, oficina_id, tipo_profesor=None):

        nuevo_empleado = Empleado(
            documento_identificacion=documento_identificacion,
            tipo_empleado=tipo_empleado,
            tipo_profesor=tipo_profesor,
            area_id=area_id,
            oficina_id=oficina_id
        )
        db.session.add(nuevo_empleado)
        db.session.commit()
        return CreateEmpleado(empleado=nuevo_empleado)

class UpdateEmpleado(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
        documento_identificacion = graphene.String(required=True)
        tipo_empleado = graphene.String(required=True)
        tipo_profesor = graphene.String()
        area_id = graphene.Int(required=True)
        oficina_id = graphene.Int(required=True)

    empleado = graphene.Field(lambda: EmpleadoType)

    def mutate(self, info, id, documento_identificacion, tipo_empleado, area_id, oficina_id, tipo_profesor=None):
        
        empleado = Empleado.query.get(id)
        if empleado:
            empleado.documento_identificacion = documento_identificacion
            empleado.tipo_empleado = tipo_empleado
            empleado.tipo_profesor = tipo_profesor
            empleado.area_id = area_id
            empleado.oficina_id = oficina_id
            db.session.commit()
        return UpdateEmpleado(empleado=empleado)

class DeleteEmpleado(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        empleado = Empleado.query.get(id)
        if empleado:
            db.session.delete(empleado)
            db.session.commit()
            return DeleteEmpleado(ok=True)
        return DeleteEmpleado(ok=False)

# -------------------------------
# Mutations agrupadas
# -------------------------------
class Mutation(graphene.ObjectType):
    create_area = CreateArea.Field()
    update_area = UpdateArea.Field()
    delete_area = DeleteArea.Field()

    create_oficina = CreateOficina.Field()
    update_oficina = UpdateOficina.Field()
    delete_oficina = DeleteOficina.Field()

    create_empleado = CreateEmpleado.Field()
    update_empleado = UpdateEmpleado.Field()
    delete_empleado = DeleteEmpleado.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
