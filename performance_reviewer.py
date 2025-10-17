# performance_reviewer.py
from datetime import datetime
from db_connections import get_mongo_collection

# ------------------ Submit Performance Review ------------------
def submit_performance_review(employee_id, reviewer_name, overall_rating,
                              strengths, areas_for_improvement,
                              comments, goals_for_next_period):
    """Insert a new performance review into MongoDB."""
    collection = get_mongo_collection()

    review_doc = {
        "employee_id": employee_id,
        "review_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "reviewer_name": reviewer_name,
        "overall_rating": overall_rating,
        "strengths": strengths,
        "areas_for_improvement": areas_for_improvement,
        "comments": comments,
        "goals_for_next_period": goals_for_next_period
    }

    try:
        collection.insert_one(review_doc)
        print(f"✅ Performance review for Employee {employee_id} added successfully!")
    except Exception as e:
        print("❌ Error inserting review:", e)

# ------------------ Get Reviews for Employee ------------------
def get_performance_reviews_for_employee(employee_id):
    """Fetch all performance reviews for a specific employee."""
    collection = get_mongo_collection()

    reviews = list(collection.find({"employee_id": employee_id}))

    if reviews:
        print(f"\n🧾 Performance Reviews for Employee ID {employee_id}:")
        print("-" * 90)
        for r in reviews:
            print(f"Date: {r['review_date']} | Reviewer: {r['reviewer_name']}")
            print(f"Rating: {r['overall_rating']}")
            print(f"Strengths: {r['strengths']}")
            print(f"Areas for Improvement: {r['areas_for_improvement']}")
            print(f"Comments: {r['comments']}")
            print(f"Goals for Next Period: {r['goals_for_next_period']}")
            print("-" * 90)
    else:
        print(f"⚠️ No reviews found for Employee ID {employee_id}.")
