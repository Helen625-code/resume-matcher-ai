
from matcher.data_gen import generate_data


def test_dataset_counts():
    candidates, jobs, outcomes = generate_data(seed=42)

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(outcomes) == 1200


def test_same_seed_produces_identical_data():
    first_run = generate_data(seed=42)
    second_run = generate_data(seed=42)

    assert first_run == second_run


def test_different_seed_produces_different_data():
    first_run = generate_data(seed=42)
    second_run = generate_data(seed=100)

    assert first_run != second_run
