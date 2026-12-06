from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)

TRANSFORMATION_REGISTRY: dict[str, type[TransformationStrategy]] = {}


def register_transformation(
    option_name: str,
    transformation_class: type[TransformationStrategy],
) -> None:
    if not option_name.strip():
        raise ValueError("Option name cannot be empty")

    option_name = option_name.strip().lower()

    if option_name in TRANSFORMATION_REGISTRY:
        raise ValueError(f"Transformation already registered for option: {option_name}")

    TRANSFORMATION_REGISTRY[option_name] = transformation_class


def create_transformation(option_name: str) -> TransformationStrategy:
    option_name = option_name.strip().lower()

    if not option_name:
        raise ValueError("Option name cannot be empty")

    transformation_class = TRANSFORMATION_REGISTRY.get(option_name)

    if transformation_class is None:
        supported = ", ".join(TRANSFORMATION_REGISTRY.keys())
        raise ValueError(
            f"Unsupported transformation option: {option_name}. Supported options: {supported}"
        )

    return transformation_class()
