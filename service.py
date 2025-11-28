from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_meal_plans(db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def get_food_items(db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def get_meal_plan_items_id(db: Session, id: int):

    query = db.query(models.MealPlanItems)
    query = query.filter(and_(models.MealPlanItems.id == id))

    meal_plan_items_one = query.first()

    meal_plan_items_one = (
        (
            meal_plan_items_one.to_dict()
            if hasattr(meal_plan_items_one, "to_dict")
            else vars(meal_plan_items_one)
        )
        if meal_plan_items_one
        else meal_plan_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_items_one": meal_plan_items_one},
    }
    return res


async def post_meal_plan_items(db: Session, raw_data: schemas.PostMealPlanItems):
    meal_plan_id: int = raw_data.meal_plan_id
    recipe_id: int = raw_data.recipe_id
    day_of_week: int = raw_data.day_of_week
    meal_type: str = raw_data.meal_type
    serving_multiplier: float = raw_data.serving_multiplier
    is_swapped: int = raw_data.is_swapped

    record_to_be_added = {
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "is_swapped": is_swapped,
        "day_of_week": day_of_week,
        "meal_plan_id": meal_plan_id,
        "serving_multiplier": serving_multiplier,
    }
    new_meal_plan_items = models.MealPlanItems(**record_to_be_added)
    db.add(new_meal_plan_items)
    db.commit()
    db.refresh(new_meal_plan_items)
    meal_plan_items_inserted_record = new_meal_plan_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_items_inserted_record": meal_plan_items_inserted_record},
    }
    return res


async def put_meal_plan_items_id(db: Session, raw_data: schemas.PutMealPlanItemsId):
    id: int = raw_data.id
    meal_plan_id: int = raw_data.meal_plan_id
    recipe_id: int = raw_data.recipe_id
    day_of_week: int = raw_data.day_of_week
    meal_type: str = raw_data.meal_type
    serving_multiplier: float = raw_data.serving_multiplier
    is_swapped: int = raw_data.is_swapped

    query = db.query(models.MealPlanItems)
    query = query.filter(and_(models.MealPlanItems.id == id))
    meal_plan_items_edited_record = query.first()

    if meal_plan_items_edited_record:
        for key, value in {
            "id": id,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "is_swapped": is_swapped,
            "day_of_week": day_of_week,
            "meal_plan_id": meal_plan_id,
            "serving_multiplier": serving_multiplier,
        }.items():
            setattr(meal_plan_items_edited_record, key, value)

        db.commit()
        db.refresh(meal_plan_items_edited_record)

        meal_plan_items_edited_record = (
            meal_plan_items_edited_record.to_dict()
            if hasattr(meal_plan_items_edited_record, "to_dict")
            else vars(meal_plan_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_items_edited_record": meal_plan_items_edited_record},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    recipe_ingredients_one = query.first()

    recipe_ingredients_one = (
        (
            recipe_ingredients_one.to_dict()
            if hasattr(recipe_ingredients_one, "to_dict")
            else vars(recipe_ingredients_one)
        )
        if recipe_ingredients_one
        else recipe_ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_one": recipe_ingredients_one},
    }
    return res


async def post_recipe_ingredients(db: Session, raw_data: schemas.PostRecipeIngredients):
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit

    record_to_be_added = {
        "unit": unit,
        "quantity": quantity,
        "recipe_id": recipe_id,
        "food_item_id": food_item_id,
    }
    new_recipe_ingredients = models.RecipeIngredients(**record_to_be_added)
    db.add(new_recipe_ingredients)
    db.commit()
    db.refresh(new_recipe_ingredients)
    recipe_ingredients_inserted_record = new_recipe_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipe_ingredients_inserted_record": recipe_ingredients_inserted_record
        },
    }
    return res


async def get_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    log_entries_one = query.first()

    log_entries_one = (
        (
            log_entries_one.to_dict()
            if hasattr(log_entries_one, "to_dict")
            else vars(log_entries_one)
        )
        if log_entries_one
        else log_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_one": log_entries_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_meal_plans(db: Session, raw_data: schemas.PostMealPlans):
    user_id: int = raw_data.user_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    diet_type: str = raw_data.diet_type
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "user_id": user_id,
        "diet_type": diet_type,
        "is_active": is_active,
        "created_at": created_at,
        "start_date": start_date,
        "updated_at": updated_at,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def put_meal_plans_id(db: Session, raw_data: schemas.PutMealPlansId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    diet_type: str = raw_data.diet_type
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "diet_type": diet_type,
            "is_active": is_active,
            "created_at": created_at,
            "start_date": start_date,
            "updated_at": updated_at,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()
        db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def delete_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def get_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def post_food_items(db: Session, raw_data: schemas.PostFoodItems):
    name: str = raw_data.name
    source: str = raw_data.source
    serving_size_g: float = raw_data.serving_size_g
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carb_g: float = raw_data.carb_g

    record_to_be_added = {
        "name": name,
        "fat_g": fat_g,
        "carb_g": carb_g,
        "source": source,
        "calories": calories,
        "protein_g": protein_g,
        "serving_size_g": serving_size_g,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def put_food_items_id(db: Session, raw_data: schemas.PutFoodItemsId):
    id: int = raw_data.id
    name: str = raw_data.name
    source: str = raw_data.source
    serving_size_g: float = raw_data.serving_size_g
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carb_g: float = raw_data.carb_g

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "fat_g": fat_g,
            "carb_g": carb_g,
            "source": source,
            "calories": calories,
            "protein_g": protein_g,
            "serving_size_g": serving_size_g,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()
        db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def post_log_entries(db: Session, raw_data: schemas.PostLogEntries):
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    meal_type: str = raw_data.meal_type
    food_item_id: int = raw_data.food_item_id
    recipe_id: int = raw_data.recipe_id
    quantity_consumed: float = raw_data.quantity_consumed
    logged_at: str = convert_to_datetime(raw_data.logged_at)

    record_to_be_added = {
        "date": date,
        "user_id": user_id,
        "logged_at": logged_at,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "food_item_id": food_item_id,
        "quantity_consumed": quantity_consumed,
    }
    new_log_entries = models.LogEntries(**record_to_be_added)
    db.add(new_log_entries)
    db.commit()
    db.refresh(new_log_entries)
    log_entries_inserted_record = new_log_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_inserted_record": log_entries_inserted_record},
    }
    return res


async def post_progress_logs(db: Session, raw_data: schemas.PostProgressLogs):
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    weight_kg: float = raw_data.weight_kg
    water_ml: int = raw_data.water_ml
    measurement_type: str = raw_data.measurement_type
    measurement_value: float = raw_data.measurement_value

    record_to_be_added = {
        "user_id": user_id,
        "log_date": log_date,
        "water_ml": water_ml,
        "weight_kg": weight_kg,
        "measurement_type": measurement_type,
        "measurement_value": measurement_value,
    }
    new_progress_logs = models.ProgressLogs(**record_to_be_added)
    db.add(new_progress_logs)
    db.commit()
    db.refresh(new_progress_logs)
    progress_logs_inserted_record = new_progress_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_inserted_record": progress_logs_inserted_record},
    }
    return res


async def put_log_entries_id(db: Session, raw_data: schemas.PutLogEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    meal_type: str = raw_data.meal_type
    food_item_id: int = raw_data.food_item_id
    recipe_id: int = raw_data.recipe_id
    quantity_consumed: float = raw_data.quantity_consumed
    logged_at: str = convert_to_datetime(raw_data.logged_at)

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))
    log_entries_edited_record = query.first()

    if log_entries_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "user_id": user_id,
            "logged_at": logged_at,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "food_item_id": food_item_id,
            "quantity_consumed": quantity_consumed,
        }.items():
            setattr(log_entries_edited_record, key, value)

        db.commit()
        db.refresh(log_entries_edited_record)

        log_entries_edited_record = (
            log_entries_edited_record.to_dict()
            if hasattr(log_entries_edited_record, "to_dict")
            else vars(log_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_edited_record": log_entries_edited_record},
    }
    return res


async def delete_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        log_entries_deleted = record_to_delete.to_dict()
    else:
        log_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_deleted": log_entries_deleted},
    }
    return res


async def get_recipe_ingredients(db: Session):

    query = db.query(models.RecipeIngredients)

    recipe_ingredients_all = query.all()
    recipe_ingredients_all = (
        [new_data.to_dict() for new_data in recipe_ingredients_all]
        if recipe_ingredients_all
        else recipe_ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_all": recipe_ingredients_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    calorie_target: int = raw_data.calorie_target
    macro_protein_pct: float = raw_data.macro_protein_pct
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "is_premium": is_premium,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "calorie_target": calorie_target,
        "macro_protein_pct": macro_protein_pct,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    calorie_target: int = raw_data.calorie_target
    macro_protein_pct: float = raw_data.macro_protein_pct
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "is_premium": is_premium,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "calorie_target": calorie_target,
            "macro_protein_pct": macro_protein_pct,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_meal_plan_items(db: Session):

    query = db.query(models.MealPlanItems)

    meal_plan_items_all = query.all()
    meal_plan_items_all = (
        [new_data.to_dict() for new_data in meal_plan_items_all]
        if meal_plan_items_all
        else meal_plan_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_items_all": meal_plan_items_all},
    }
    return res


async def get_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def put_progress_logs_id(db: Session, raw_data: schemas.PutProgressLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    weight_kg: float = raw_data.weight_kg
    water_ml: int = raw_data.water_ml
    measurement_type: str = raw_data.measurement_type
    measurement_value: float = raw_data.measurement_value

    query = db.query(models.ProgressLogs)
    query = query.filter(and_(models.ProgressLogs.id == id))
    progress_logs_edited_record = query.first()

    if progress_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "log_date": log_date,
            "water_ml": water_ml,
            "weight_kg": weight_kg,
            "measurement_type": measurement_type,
            "measurement_value": measurement_value,
        }.items():
            setattr(progress_logs_edited_record, key, value)

        db.commit()
        db.refresh(progress_logs_edited_record)

        progress_logs_edited_record = (
            progress_logs_edited_record.to_dict()
            if hasattr(progress_logs_edited_record, "to_dict")
            else vars(progress_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_edited_record": progress_logs_edited_record},
    }
    return res


async def delete_progress_logs_id(db: Session, id: int):

    query = db.query(models.ProgressLogs)
    query = query.filter(and_(models.ProgressLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        progress_logs_deleted = record_to_delete.to_dict()
    else:
        progress_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_deleted": progress_logs_deleted},
    }
    return res


async def get_log_entries(db: Session):

    query = db.query(models.LogEntries)

    log_entries_all = query.all()
    log_entries_all = (
        [new_data.to_dict() for new_data in log_entries_all]
        if log_entries_all
        else log_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_all": log_entries_all},
    }
    return res


async def put_recipe_ingredients_recipe_id(
    db: Session, raw_data: schemas.PutRecipeIngredientsRecipeId
):
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))
    recipe_ingredients_edited_record = query.first()

    if recipe_ingredients_edited_record:
        for key, value in {
            "unit": unit,
            "quantity": quantity,
            "recipe_id": recipe_id,
            "food_item_id": food_item_id,
        }.items():
            setattr(recipe_ingredients_edited_record, key, value)

        db.commit()
        db.refresh(recipe_ingredients_edited_record)

        recipe_ingredients_edited_record = (
            recipe_ingredients_edited_record.to_dict()
            if hasattr(recipe_ingredients_edited_record, "to_dict")
            else vars(recipe_ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_edited_record": recipe_ingredients_edited_record},
    }
    return res


async def delete_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipe_ingredients_deleted = record_to_delete.to_dict()
    else:
        recipe_ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_deleted": recipe_ingredients_deleted},
    }
    return res


async def delete_meal_plan_items_id(db: Session, id: int):

    query = db.query(models.MealPlanItems)
    query = query.filter(and_(models.MealPlanItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plan_items_deleted = record_to_delete.to_dict()
    else:
        meal_plan_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_items_deleted": meal_plan_items_deleted},
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_progress_logs(db: Session):

    query = db.query(models.ProgressLogs)

    progress_logs_all = query.all()
    progress_logs_all = (
        [new_data.to_dict() for new_data in progress_logs_all]
        if progress_logs_all
        else progress_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_all": progress_logs_all},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    prep_time_min: int = convert_to_datetime(raw_data.prep_time_min)
    total_calories: float = raw_data.total_calories
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "is_public": is_public,
        "created_at": created_at,
        "instructions": instructions,
        "prep_time_min": prep_time_min,
        "total_calories": total_calories,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    prep_time_min: int = convert_to_datetime(raw_data.prep_time_min)
    total_calories: float = raw_data.total_calories
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "is_public": is_public,
            "created_at": created_at,
            "instructions": instructions,
            "prep_time_min": prep_time_min,
            "total_calories": total_calories,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def get_progress_logs_id(db: Session, id: int):

    query = db.query(models.ProgressLogs)
    query = query.filter(and_(models.ProgressLogs.id == id))

    progress_logs_one = query.first()

    progress_logs_one = (
        (
            progress_logs_one.to_dict()
            if hasattr(progress_logs_one, "to_dict")
            else vars(progress_logs_one)
        )
        if progress_logs_one
        else progress_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_one": progress_logs_one},
    }
    return res
