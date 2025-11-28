from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    calorie_target: Optional[int]=None
    macro_protein_pct: Optional[float]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    calorie_target: Optional[int]=None
    macro_protein_pct: Optional[float]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carb_g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carb_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    total_calories: Optional[float]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    total_calories: Optional[float]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    diet_type: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    diet_type: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlanItems(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_week: Optional[int]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[float]=None
    is_swapped: Optional[int]=None


class ReadMealPlanItems(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_week: Optional[int]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[float]=None
    is_swapped: Optional[int]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_consumed: Optional[float]=None
    logged_at: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_consumed: Optional[float]=None
    logged_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ProgressLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    measurement_type: Optional[str]=None
    measurement_value: Optional[float]=None


class ReadProgressLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    measurement_type: Optional[str]=None
    measurement_value: Optional[float]=None
    class Config:
        from_attributes = True




class PostMealPlanItems(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_week: Optional[int]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[Any]=None
    is_swapped: Optional[int]=None

    class Config:
        from_attributes = True



class PutMealPlanItemsId(BaseModel):
    id: Optional[int]=None
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_week: Optional[int]=None
    meal_type: Optional[str]=None
    serving_multiplier: Optional[Any]=None
    is_swapped: Optional[int]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[Any]=None
    diet_type: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    start_date: Optional[Any]=None
    diet_type: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carb_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carb_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    date: Optional[Any]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_consumed: Optional[Any]=None
    logged_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProgressLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    measurement_type: Optional[str]=None
    measurement_value: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    date: Optional[Any]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_consumed: Optional[Any]=None
    logged_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    calorie_target: Optional[int]=None
    macro_protein_pct: Optional[Any]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    calorie_target: Optional[int]=None
    macro_protein_pct: Optional[Any]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProgressLogsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    measurement_type: Optional[str]=None
    measurement_value: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    total_calories: Optional[Any]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    total_calories: Optional[Any]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlanItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plan_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProgressLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_progress_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMealPlanItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plan_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProgressLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_progress_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
