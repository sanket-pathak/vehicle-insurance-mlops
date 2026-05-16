from dataclasses import dataclass


@dataclass
class DataIngestionArtifact:
    trained_file_path:str 
    test_file_path:str


@dataclass
class DataValidationArtifact:
    is_valid: bool = True


@dataclass
class DataTransformationArtifact:
    transformed_train_path: str = None
    transformed_test_path: str = None
    transform_object_path: str = None


@dataclass
class ModelTrainerArtifact:
    trained_model_path: str = None
    expected_score: float = None


@dataclass
class ModelEvaluationArtifact:
    is_model_accepted: bool = False
    improved_accuracy: float = None


@dataclass
class ModelPusherArtifact:
    pusher_model_dir: str = None
    pusher_model_s3_key: str = None

