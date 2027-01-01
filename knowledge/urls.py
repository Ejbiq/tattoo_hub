from rest_framework.routers import DefaultRouter

from .views import ArtistViewSet, NeedleTypeViewSet, StyleViewSet

router = DefaultRouter()
router.register("styles", StyleViewSet)
router.register("needles", NeedleTypeViewSet)
router.register("artists", ArtistViewSet)

urlpatterns = router.urls
