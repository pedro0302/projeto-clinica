from rest_framework.routers import DefaultRouter
from .views import AgendaViewSet

router = DefaultRouter()
router.register(r'', AgendaViewSet)

urlpatterns = router.urls
