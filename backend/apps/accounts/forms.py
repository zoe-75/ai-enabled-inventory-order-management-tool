from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserChangeForm, UserCreationForm


User = get_user_model()


class AdminUserCreationForm(UserCreationForm):
    """
    Form for creating users through Django Admin.
    """

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "email",
            "first_name",
            "last_name",
            "is_active",
            "is_staff",
        )


class AdminUserChangeForm(UserChangeForm):
    """
    Form for updating existing users through Django Admin.
    """

    class Meta(UserChangeForm.Meta):
        model = User
        fields = "__all__"