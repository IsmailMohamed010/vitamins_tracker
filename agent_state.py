from typing import Annotated, Any
from typing_extensions import TypedDict


class vitimins(TypedDict):
    vitamin_c: Annotated[list[str], "vitamin_c"]
    vitamin_d: Annotated[list[str], "vitamin_d"]
    vitimin_b12: Annotated[list[str], "vitamin_b12"]
    vitimin_a: Annotated[list[str], "vitimin_a"]
    vitimin_b9: Annotated[list[str], "vitimin_b9"]
    vitimin_iron: Annotated[list[str], "vitimin_iron"]


class avtivity_log(TypedDict):
    date: Annotated[str, "date"]
    activities: Annotated[list[str], "activities"]


class food_log(TypedDict):
    date: Annotated[str, "date"]
    type_food: Annotated[str, "type_food"]
    foods: Annotated[list[str], "foods"]


class health_metrics(TypedDict):
    date: Annotated[str, "date"]
    blood_pressure: Annotated[str, "blood_pressure"]
    sleep_hours: Annotated[float, "sleep_hours"]
    weight: Annotated[float, "weight"]
    water_intake_liters: Annotated[float, "water_intake_liters"]
    steps_walked: Annotated[int, "steps_walked"]
    stress_level: Annotated[int, "stress_level"]


class AgentState(TypedDict):
    vitimins: Annotated[vitimins, "vitimins"]
    activity_log: Annotated[list[avtivity_log], "activity_log"]
    food_log: Annotated[list[food_log], "food_log"]
    health_metrics: Annotated[list[health_metrics], "health_metrics"]
    files: Annotated[list[dict[str, Any]], "files"]