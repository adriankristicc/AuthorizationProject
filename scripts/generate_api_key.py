from uuid import
from dotenv import load_dotenv
import os



def generate_and_save_api_key():
    load_dotenv()


    api_key = str(uuid4())
    print(f"Generated aoi key: {api_key} ")

    root_drectory = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    env_file = os.path.join(root_drectory, '.env')

    if not os.path.isfile(env_file):
        open(env_file, 'w').close()

        existing_keys = os.getenv("API_KEY", "")

        if existing_keys:
            existing_keys = existing_keys.strip(', ')
            new_keys = f"{existing_keys}{api_key}" if existing_keys else api_key
        else:
            new_keys = api_key

            set_key(env_file, key_to_set:"API_KEYS", new_keys)
            print(f"API keys updated to {new_keys}")

            generate_and_save_api_key()