test_settings = {"theme": "dark", "volume": "50"}

def add_setting(settings, pair):
    key, value = pair
    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, pair):
    key, value = pair
    key = key.lower()
    value = value.lower()

    if key not in settings:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

    settings[key] = value
    return f"Setting '{key}' updated to '{value}' successfully!"

def delete_setting(settings, key):
    key = key.lower()

    if key not in settings:
        return 'Setting not found!'

    settings.pop(key)
    return f"Setting '{key}' deleted successfully!"

def view_settings(settings):
    if len(settings) == 0:
        return 'No settings available.'

    settings_string = 'Current User Settings:\n'

    for key, value in settings.items():
        settings_string += f'{key.capitalize()}: {value}\n'

    return settings_string

