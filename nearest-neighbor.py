import math
from enum import Enum


class State(Enum):
    START = "S0"
    INPUT_DATASET = "S1"
    INPUT_QUERY = "S2"
    RESULT = "S3"
    ERROR = "S4"


def validasi_titik(point):
    if len(point) != 2:
        return False

    try:
        float(point[0])
        float(point[1])
        return True
    except ValueError:
        return False


def nearest_neighbor(dataset, query):

    nearest = None
    min_distance = float("inf")

    for point in dataset:

        distance = math.sqrt(
            (point[0] - query[0]) ** 2 +
            (point[1] - query[1]) ** 2
        )

        if distance < min_distance:
            min_distance = distance
            nearest = point

    return nearest, min_distance


def main():

    state = State.START

    print("Nearest Neighbor Search")
    state = State.INPUT_DATASET

    try:

        print("\nMasukkan jumlah \ntitik dataset:")
        n = int(input("> "))

        if n <= 0:
            state = State.ERROR
            raise ValueError(
                "Dataset harus berisi minimal 1 titik"
            )

        dataset = []

        print("\nInput titik dataset")

        for i in range(n):

            print(f"Titik ke-{i+1}")

            x = input("x : ")
            y = input("y : ")

            point = (x, y)

            if not validasi_titik(point):
                state = State.ERROR
                raise ValueError(
                    "Koordinat harus berupa angka"
                )

            dataset.append(
                (float(x), float(y))
            )

        state = State.INPUT_QUERY

        print("\nInput Query Point")

        qx = input("x : ")
        qy = input("y : ")

        query = (qx, qy)

        if not validasi_titik(query):
            state = State.ERROR
            raise ValueError(
                "Query tidak valid"
            )

        query = (
            float(qx),
            float(qy)
        )

        nearest, distance = nearest_neighbor(
            dataset,
            query
        )

        state = State.RESULT

        print("\n HASIL")
        print(f"Query           : {query}")
        print(f"Titik Terdekat  : {nearest}")
        print(
            f"Jarak           : {distance:.3f}"
        )

    except Exception as e:

        state = State.ERROR

        print("\nERROR:")
        print(e)

    finally:

        print("\nState Akhir:", state.value)


if __name__ == "__main__":
    main()