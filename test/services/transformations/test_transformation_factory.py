import pytest
from python_data_toolkit.services.transformations.transformation_factory import (
    register_transformation,
    create_transformation,
    TRANSFORMATION_REGISTRY,
)
from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)
from python_data_toolkit.services.transformations.trim import TrimTransformation
from python_data_toolkit.services.transformations.duplicates import (
    DuplicateRowsTransformation,
)
from python_data_toolkit.services.transformations.empty_rows import (
    EmptyRowsTransformation,
)

PARAM_NAME = "options, expected"

PARAM_VALUES: list[tuple[list[str], list[type[TransformationStrategy]]]] = [
    (["trim"], [TrimTransformation]),
    (["trim", "remove_duplicates"], [TrimTransformation, DuplicateRowsTransformation]),
    (
        ["trim", "remove_duplicates", "remove_empty_rows"],
        [TrimTransformation, DuplicateRowsTransformation, EmptyRowsTransformation],
    ),
]


CREATE_PARAMS: list[tuple[str, type[TransformationStrategy]]] = [
    ("trim", TrimTransformation),
    ("remove_duplicates", DuplicateRowsTransformation),
    ("remove_empty_rows", EmptyRowsTransformation),
]


@pytest.fixture
def transformation_registry() -> None:
    TRANSFORMATION_REGISTRY.clear()


@pytest.mark.parametrize(PARAM_NAME, PARAM_VALUES)
def test_register_transformation(
    options: list[str],
    expected: list[type[TransformationStrategy]],
    transformation_registry: None,
) -> None:
    for option_name, transformation_class in zip(options, expected):
        register_transformation(option_name, transformation_class)
        assert TRANSFORMATION_REGISTRY[option_name] is transformation_class


def test_register_transformation_empty_option(transformation_registry: None) -> None:
    with pytest.raises(ValueError, match="Option name cannot be empty"):
        register_transformation("", TrimTransformation)


def test_register_transformation_duplicate_option(
    transformation_registry: None,
) -> None:
    register_transformation("trim", TrimTransformation)
    with pytest.raises(
        ValueError, match="Transformation already registered for option: trim"
    ):
        register_transformation("trim", TrimTransformation)


def test_register_transformation_case_insensitive(
    transformation_registry: None,
) -> None:
    register_transformation("trim", TrimTransformation)
    with pytest.raises(
        ValueError, match="Transformation already registered for option: trim"
    ):
        register_transformation("TRIM", TrimTransformation)


def test_register_transformation_with_whitespace(transformation_registry: None) -> None:
    register_transformation("  trim  ", TrimTransformation)

    assert TRANSFORMATION_REGISTRY["trim"] is TrimTransformation


@pytest.mark.parametrize("option_name, expected_class", CREATE_PARAMS)
def test_create_transformation(
    option_name: str,
    expected_class: type[TransformationStrategy],
    transformation_registry: None,
) -> None:
    register_transformation(option_name, expected_class)
    transformation = create_transformation(option_name)
    assert type(transformation) is expected_class


def test_create_transformation_empty_option(transformation_registry: None) -> None:
    with pytest.raises(ValueError, match="Option name cannot be empty"):
        create_transformation("")


def test_create_transformation_unsupported_option(
    transformation_registry: None,
) -> None:
    with pytest.raises(
        ValueError,
        match="Unsupported transformation option: unsupported. Supported options: ",
    ):
        create_transformation("unsupported")


def test_create_transformation_unsupported_option_lists_supported_options(
    transformation_registry: None,
) -> None:
    register_transformation("trim", TrimTransformation)

    with pytest.raises(
        ValueError,
        match="Unsupported transformation option: unsupported. Supported options: trim",
    ):
        create_transformation("unsupported")


def test_create_transformation_case_insensitive(
    transformation_registry: None,
) -> None:
    register_transformation("trim", TrimTransformation)
    transformation = create_transformation("TRIM")
    assert type(transformation) is TrimTransformation


def test_create_transformation_with_whitespace(transformation_registry: None) -> None:
    register_transformation("trim", TrimTransformation)
    transformation = create_transformation("  trim  ")
    assert type(transformation) is TrimTransformation
