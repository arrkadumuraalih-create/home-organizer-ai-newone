
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials are missing in .env")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def save_home_plan(room_name, requirements, ai_suggestions):

    data = {
        "room_name": room_name,
        "requirements": requirements,
        "ai_suggestions": ai_suggestions
    }

    response = supabase.table("home_plans").insert(data).execute()

    return response


def get_home_plans():

    response = (
        supabase.table("home_plans")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    return response.data


def delete_home_plan(plan_id):

    response = (
        supabase.table("home_plans")
        .delete()
        .eq("id", plan_id)
        .execute()
    )

    return response
