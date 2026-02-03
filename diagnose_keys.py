import os
import sys
import json
from dotenv import load_dotenv

# Add app directory to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app import create_app
from app.services.supabase_service import SupabaseService
from app.services.security_service import SecurityService
from app.services.ai_service import AIService

def diagnose_all_keys():
    app = create_app()
    with app.app_context():
        print("--- Global Keys Diagnostic ---")
        client = SupabaseService.get_client(use_service_role=True)
        
        # Get all keys
        keys_res = client.table('api_keys').select('*, users(email)').execute()
        
        if not keys_res.data:
            print("No keys found in the entire database.")
            return
            
        print(f"Found {len(keys_res.data)} total keys.")
        
        for record in keys_res.data:
            email = record.get('users', {}).get('email', 'Unknown')
            name = record['key_name']
            encrypted = record['encrypted_key']
            
            print(f"\nUser: {email} | Key: {name}")
            
            # Decrypt
            try:
                decrypted = SecurityService.decrypt_api_key(encrypted)
                masked = SecurityService.mask_api_key(decrypted)
                print(f"  - Decryption: SUCCESS ({masked})")
                print(f"  - Length: {len(decrypted)}")
                if decrypted != decrypted.strip():
                    print(f"  - WARNING: Leading/trailing whitespace detected!")
                
                # Test
                is_valid, error = AIService.test_api_key(decrypted)
                if is_valid:
                    print(f"  - API Validation: SUCCESS")
                else:
                    print(f"  - API Validation: FAILED ({error})")
                    
            except Exception as e:
                print(f"  - Decryption: FAILED ({str(e)})")

if __name__ == "__main__":
    load_dotenv()
    diagnose_all_keys()
