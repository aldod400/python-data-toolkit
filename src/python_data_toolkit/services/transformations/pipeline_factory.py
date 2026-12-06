from dataclasses import fields

from python_data_toolkit.application.options import TransformationOptions
from python_data_toolkit.services.transformations.pipeline import TransformationPipeline
from python_data_toolkit.services.transformations.transformation_factory import (
    create_transformation,
)
from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)


def create_pipeline(
    options: TransformationOptions,
) -> TransformationPipeline:
    transformations: list[TransformationStrategy] = []
    for field in fields(options):
        transformation_name = field.name
        transformation_value = getattr(options, transformation_name)
        if transformation_value:
            transformation = create_transformation(transformation_name)
            transformations.append(transformation)

    return TransformationPipeline(transformations)
