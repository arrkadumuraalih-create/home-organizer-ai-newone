
from database import save_home_plan, get_home_plans

save_home_plan(
    "Bedroom",
    "Organize clothes and books",
    "Keep clothes in categories and arrange books on shelves."
)

print("Plan saved successfully!")

plans = get_home_plans()

print("\nSAVED HOME PLANS:")

for plan in plans:
    print(plan)
