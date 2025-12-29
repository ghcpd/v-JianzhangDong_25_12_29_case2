from typing import Dict, List, Any

data_store: Dict[str, Any] = {
    "users": {},
    "posts": []
}

def save_user(user_id: str, user_data: str):
    data_store["users"][user_id] = user_data

def save_post(post_data: Dict[str, str]):
    data_store["posts"].append(post_data)
