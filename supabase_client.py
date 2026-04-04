from supabase import create_client, Client

SUPABASE_URL = "https://vwtfscpwxcapsbnvkcze.supabase.co"
SUPABASE_KEY = "sb_publishable_PeMm0R4WuYPnLEvE4A7EMw_YO_0nRF7"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)