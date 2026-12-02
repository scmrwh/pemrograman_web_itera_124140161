from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPBadRequest

from ..services.category import CategoryService
from ..schemas.category import CategorySchema


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    """Get all active categories."""
    categories = CategoryService.get_all_categories(request.dbsession)
    schema = CategorySchema(many=True)
    return schema.dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    """Create a new category."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = CategorySchema()
    try:
        category_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    category = CategoryService.create_category(request.dbsession, category_data)
    request.response.status = 201
    return CategorySchema().dump(category)