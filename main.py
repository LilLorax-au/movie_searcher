import asyncio
from Utils import BinarySearchTree as BTS
from Utils import Movie
import pandas as pd


file_name: str = "Cleaned Dataset_Netflix Movies and TV Shows .xlsx"

async def main():
    master_list: list[Movie] = []
    title_dict: dict[str, Movie] = {}
    index_tree: BTS = BTS()
    app_loop_state = True

    load_task = asyncio.create_task(load_structures(master_list, title_dict, index_tree))

    while app_loop_state == True:
        user_input = input("What would you like to do?"
                           ""
                           "Type 'quit' to exit: ")

async def load_structures(master_list: list, title_dict: dict, index_tree: BTS):
    print("Loading data...")
    df = pd.read_excel(file_name)
    df["movie_id"] = df["movie_id"].str.replace(r"s", "").astype(int)

    for index, row in df.iterrows():
        new_movie = Movie(
            row["movie_id"],
            row["type"],
            row["title"],
            row["director"],
            row["release_year"],
            row["rating"],
            row["duration"],
            row["genre"]
        )
        master_list.append(new_movie)
        title_dict[new_movie.title] = new_movie
        index_tree.insert(new_movie.movie_id)


    return True


if __name__ == "__main__":
    asyncio.run(main())
