from pydantic import BaseModel
from tensorflow.python.data.ops.optional_ops import Optional


class RecipeBase(BaseModel):
    name:str
    description:Optional[str] = None
    ingridedients

class RecipeCreate
class Recipe