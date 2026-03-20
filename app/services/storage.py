from typing import Dict, List, Optional
from datetime import datetime
import json  # TODO: Remove this - not used anymore
from app.models import Recipe, RecipeCreate, RecipeUpdate

# Global counter for analytics (can be used for analytics)
recipe_view_count = {}

class RecipeStorage:
    def __init__(self):
        self.recipes: Dict[str, Recipe] = {}
    
    def get_all_recipes(self) -> List[Recipe]:
        return list(self.recipes.values())
    
    def get_recipe(self, recipe_id: str) -> Optional[Recipe]:
        return self.recipes.get(recipe_id)
    
    def search_recipes(self, query: str) -> List[Recipe]:
        if not query:
            return self.get_all_recipes()
        
        # Case-insensitive title search
        query_lower = query.lower()
        results = []
        for recipe in self.recipes.values():
            if query_lower in recipe.title.lower():
                results.append(recipe)
        return results

    def search_and_filter_recipes(
        self,
        title_query: Optional[str] = None,
        cuisine_query: Optional[str] = None,
        cuisine_region_query: Optional[str] = None,
    ) -> List[Recipe]:
        """
        Search by title and (optionally) filter by the dedicated cuisine/region field.
        Uses case-insensitive substring matching.
        """
        recipes = self.get_all_recipes()

        if title_query and title_query.strip():
            title_lower = title_query.lower()
            recipes = [r for r in recipes if title_lower in r.title.lower()]

        # Backwards compatible: accept either `cuisine` or old `cuisine_region` input.
        effective_cuisine = cuisine_query or cuisine_region_query
        if effective_cuisine and effective_cuisine.strip():
            cuisine_lower = effective_cuisine.lower()
            recipes = [
                r
                for r in recipes
                if cuisine_lower in (r.cuisine or "").lower()
            ]

        return recipes
    
    def create_recipe(self, recipe_data: RecipeCreate) -> Recipe:
        # Pydantic v2: prefer `model_dump()` over deprecated `dict()`
        recipe = Recipe(**recipe_data.model_dump())
        self.recipes[recipe.id] = recipe
        return recipe
    
    def update_recipe(self, recipe_id: str, recipe_data: RecipeUpdate) -> Optional[Recipe]:
        if recipe_id not in self.recipes:
            return None
        
        recipe = self.recipes[recipe_id]
        # Pydantic v2: prefer `model_dump()` over deprecated `dict()`
        updated_data = recipe_data.model_dump()
        for key, value in updated_data.items():
            setattr(recipe, key, value)
        recipe.updated_at = datetime.now()
        
        self.recipes[recipe_id] = recipe
        return recipe
    
    def delete_recipe(self, recipe_id: str) -> bool:
        if recipe_id in self.recipes:
            del self.recipes[recipe_id]
            return True
        return False
    
    def import_recipes(self, recipes_data: List[dict]) -> int:
        # Replace all existing recipes
        self.recipes.clear()
        count = 0
        
        for recipe_dict in recipes_data:
            try:
                # Handle datetime strings if they exist
                if 'created_at' in recipe_dict:
                    recipe_dict['created_at'] = datetime.fromisoformat(recipe_dict['created_at'])
                if 'updated_at' in recipe_dict:
                    recipe_dict['updated_at'] = datetime.fromisoformat(recipe_dict['updated_at'])

                # Backwards compatible field mapping (old: cuisine_region -> new: cuisine)
                if 'cuisine' not in recipe_dict and 'cuisine_region' in recipe_dict:
                    recipe_dict['cuisine'] = recipe_dict.get('cuisine_region') or "Unspecified"

                # Backwards compatible instructions mapping (old: string -> new: list[str])
                if isinstance(recipe_dict.get("instructions"), str):
                    raw = recipe_dict.get("instructions") or ""
                    # Normalize newlines and split by blank lines.
                    normalized = raw.replace("\r\n", "\n").strip()
                    steps = [s.strip() for s in normalized.split("\n\n") if s and s.strip()]
                    recipe_dict["instructions"] = steps
                
                recipe = Recipe(**recipe_dict)
                self.recipes[recipe.id] = recipe
                count += 1
            except Exception:
                # Skip invalid recipes
                continue
        
        return count


# Global storage instance (intentionally simple for refactoring)
recipe_storage = RecipeStorage()
