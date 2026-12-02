import json
settings_file = "settings.json"
default_settings = {
    'theme': 'light',
    'volume': 'high',
    'notifications': 'enabled'
}

def add_setting(settings, new_settings):
    """Adds a new setting to the settings dictionary.
    Keys and values are stripped off whitespaces and lowercased.
    Args:
    	settings (dict): The current settings.
    	new_setrings (tuple): A (key, value) pair of strings to be added.
    Returns:
    	str: a message saying whether the sstting was added, already exists or was rejected because the key is blank."""
    key, value = new_settings
    key = key.strip().lower()
    value = value.strip().lower()
    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    elif key == "":
        return "Setting cannot be blank!"
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, new_settings):
    """Updates thevalue of an existing setting.
    Args:
    	settings (dict): The current settings.
    	new_settings (tuple: A (key, value) pair of settings to be updated.
    Returns:
    	str: A message saying whether the setting was updated, does not extst or was rejected because the key was blank."""
    key, value = new_settings
    key = key.strip().lower()
    value = value.strip().lower()
    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    elif key == "":
        return "Invalid Setting."
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, delete):
    """Deletes a setting from the settings dictionary.
    Args:
    	settings (dict): The current settings.
    	delete (str): The name of the setting to remove.
    Returns:
    	str: a message saying whether the setting was deleted, was not found or was rejected because the key was blank."""
    delete = delete.strip().lower()
    if delete in settings:
        del settings[delete]
        return f"Setting '{delete}' deleted successfully!"
    elif delete == "":
        return "Invalid setting."
    else:
        return f"Setting '{delete}' not found!"

def view_settings(settings):
    """Return the current settings as a formatted, printable string."""
    if not settings:
        return "No settings available."
        
    setting_str = "Current User Settings:\n"
    for setting, value in settings.items():
        setting_str += f"{setting.capitalize()}: {value}\n"
    return setting_str
    
def save_settings(settings):
    """Writh the current settings dictionary to 'settings.json'"""
    with open(settings_file, "w", encoding="utf-8") as file:
        json.dump (settings, file, indent=4)
    
def load_settings():
    """Load settings from 'settings.json'"""
    try:
        with open(settings_file, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return default_settings.copy()


def main():
    """Runs the interactive menu, changes are saves as soon as they are made."""
    
    settings = load_settings()
    while True:
        print("\n--- User Configuration Manager ---")
        print("1. Add a setting")
        print("2. Update a setting")
        print("3. Delete a setting")
        print("4. View all settings")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == "1":
            key = input("Enter a setting to add: ")
            value = input("Enter a value: ")
            print(add_setting(settings, (key, value)))
            save_settings(settings)
        
        elif choice == "2":
            key = input("Enter a setting to update: ")
            value = input("Enter a value: ")
            print(update_setting(settings, (key, value)))
            save_settings(settings)
            
        elif choice == "3":
            delete = input("Enter a setting to delete: ")
            print(delete_setting(settings, delete))
            save_settings(settings)
            
        elif choice == "4":
            print(view_settings(settings))
            
        elif choice == "5":
            print("Exiting program...")
            break
        
        else:
            print("Invalid option! Please try again")

if __name__ == "__main__":
    main()
