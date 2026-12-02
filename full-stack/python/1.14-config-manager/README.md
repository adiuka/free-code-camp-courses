# Build a User Configuration Manager

Build functions to add, update, delete, and view user settings (theme, language, notifications, etc.). Complete all user stories and get all tests to pass.

## Task

### `add_setting(settings, pair)`
- `settings` is a dictionary, `pair` is a tuple `(key, value)`.
- Convert key and value to lowercase.
- If the key exists, return `Setting '[key]' already exists! Cannot add a new setting with this name.`
- Otherwise, add it and return `Setting '[key]' added with value '[value]' successfully!`

### `update_setting(settings, pair)`
- Convert key and value to lowercase.
- If the key exists, update its value and return `Setting '[key]' updated to '[value]' successfully!`
- Otherwise, return `Setting '[key]' does not exist! Cannot update a non-existing setting.`

### `delete_setting(settings, key)`
- Convert the key to lowercase.
- If the key exists, remove it and return `Setting '[key]' deleted successfully!`
- Otherwise, return `Setting not found!`

### `view_settings(settings)`
- If empty, return `No settings available.`
- Otherwise, return a string starting with `Current User Settings:`, then each setting on its own line as `Key: value` (key capitalized), ending with a newline after the last setting.

```
Current User Settings:
Theme: dark
Notifications: enabled
Volume: high
```

### `test_settings`
- Create a dictionary named `test_settings` with some preferences in it.

## Notes

**What is the tuple?** A pair like `("Theme", "Dark")`: first item is the key (the setting's name), second is the value. Unpack it with `key, value = pair`.

**Checking if a key exists:** use `if key in settings:`. No loop needed.

**Looping over a dict:** `for key, value in settings.items():` (without `.items()` you only get keys).

**Lowercase:** `.lower()`

**Capitalize first letter:** `.capitalize()` (use this for the keys in `view_settings`)

**Starter example:**

```python
def add_setting(settings, pair):
    key, value = pair
    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"


test_settings = {"theme": "dark", "volume": "50"}
```