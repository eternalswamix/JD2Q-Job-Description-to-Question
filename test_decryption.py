import os
import sys
from dotenv import load_dotenv

# Add app directory to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app import create_app
from app.services.supabase_service import SupabaseService
from app.services.security_service import SecurityService
from app.services.ai_service import AIService

def test_db_keys():
    load_dotenv()
    app = create_app()
    with app.app_context():
        print("--- Testing API Keys from Database ---")
        
        # Use Anon client since Service Role key is invalid
        client = SupabaseService.get_client(use_service_role=False)
        
        # Test if we can see keys (Anon might work if RLS is loose)
        try:
            res = client.table('api_keys').select('*').execute()
            keys = res.data or []
        except Exception as e:
            print(f"Error fetching keys with Anon client: {e}")
            print("Try updating your SUPABASE_SERVICE_ROLE_KEY in .env")
            return

        if not keys:
            print("No keys accessible with current client.")
            return

        print(f"Found {len(keys)} keys.")
        for k in keys:
            name = k['key_name']
            encrypted = k['encrypted_key']
            
            print(f"\nProcessing Key: {name}")
            try:
                decrypted = SecurityService.decrypt_api_key(encrypted)
                is_valid, err = AIService.test_api_key(decrypted)
                
                if is_valid:
                    print(f"  [SUCCESS] Key is valid and working.")
                else:
                    print(f"  [FAILED] API Error: {err}")
                    print(f"  First 5 chars: {decrypted[:5]}...")
                    
            except Exception as e:
                print(f"  [ERROR] Decryption or test failed: {e}")

if __name__ == "__main__":
    test_db_keys()
