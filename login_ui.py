def render_login_form():
    return "Sign in\nUsername: ______\nPassword: ______\n[ Submit ]"


def validate_credentials(username, password):
    return bool(username.strip() and password)


if __name__ == "__main__":
    print(render_login_form())
