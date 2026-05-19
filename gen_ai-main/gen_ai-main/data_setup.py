import pandas as pd

def create_mock_movie_data():
    movies = [
        {"title": "Inception", "genre": "Sci-Fi, Action", "year": 2010, "plot": "A skilled thief is given a chance at redemption if he can successfully perform inception: planting an idea into the mind of a C.E.O. by entering his dreams. The team navigates complex dream layers, dealing with subconscious projections and gravity-defying action."},
        {"title": "The Matrix", "genre": "Sci-Fi, Action", "year": 1999, "plot": "A computer hacker learns from mysterious rebels about the true nature of his reality: humanity is unknowingly trapped in a simulated reality, the Matrix, created by intelligent machines to distract humans while using their bodies as an energy source."},
        {"title": "Interstellar", "genre": "Sci-Fi, Drama", "year": 2014, "plot": "Earth's future has been riddled by disasters, famines, and droughts. A team of explorers travels through a wormhole in space in an attempt to ensure humanity's survival, dealing with the devastating effects of time dilation and gravity on distant planets."},
        {"title": "The Dark Knight", "genre": "Action, Crime", "year": 2008, "plot": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice."},
        {"title": "Spirited Away", "genre": "Animation, Fantasy", "year": 2001, "plot": "During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits, and where humans are changed into beasts. She must work in a magical bathhouse to free her parents."},
        {"title": "Gladiator", "genre": "Action, Drama", "year": 2000, "plot": "A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family and sent him into slavery. He rises through the ranks of the gladiatorial arena to avenge his family and his true emperor."},
        {"title": "Parasite", "genre": "Thriller, Drama", "year": 2019, "plot": "Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan, as the Kims infiltrate the Parks' household by posing as highly qualified unrelated individuals."},
        {"title": "The Lord of the Rings: The Fellowship of the Ring", "genre": "Fantasy, Adventure", "year": 2001, "plot": "A meek Hobbit from the Shire and eight companions set out on a journey to destroy the powerful One Ring and save Middle-earth from the Dark Lord Sauron. They face treacherous mountains, dark mines, and fearsome monsters."},
        {"title": "Jurassic Park", "genre": "Sci-Fi, Adventure", "year": 1993, "plot": "A pragmatic paleontologist touring an almost complete theme park on an island in Central America is tasked with protecting a couple of kids after a power failure causes the park's cloned dinosaurs to run loose."},
        {"title": "The Truman Show", "genre": "Drama, Comedy", "year": 1998, "plot": "An insurance salesman discovers his whole life is actually a reality TV show. He tries to escape his manufactured island hometown and the watchful eye of the show's creator to find the real world."},
        {"title": "Terminator 2: Judgment Day", "genre": "Sci-Fi, Action", "year": 1991, "plot": "A cyborg, identical to the one who failed to kill Sarah Connor, must now protect her ten year old son, John Connor, from a more advanced and powerful cyborg that can morph into liquid metal."},
        {"title": "Mad Max: Fury Road", "genre": "Action, Sci-Fi", "year": 2015, "plot": "In a post-apocalyptic wasteland, a woman rebels against a tyrannical ruler in search of her homeland with the aid of a group of female prisoners, a psychotic worshiper, and a drifter named Max. They engage in a high-speed chase across the desert."},
        {"title": "A Quiet Place", "genre": "Horror, Sci-Fi", "year": 2018, "plot": "In a post-apocalyptic world, a family is forced to live in silence while hiding from monsters with ultra-sensitive hearing. They must use sign language and sand paths to survive in isolation."},
        {"title": "Whiplash", "genre": "Drama, Music", "year": 2014, "plot": "A promising young drummer enrolls at a cut-throat music conservatory where his dreams of greatness are mentored by an instructor who will stop at nothing to realize a student's potential, using terrifying psychological abuse."},
        {"title": "Good Will Hunting", "genre": "Drama", "year": 1997, "plot": "Will Hunting, a janitor at M.I.T., has a gift for mathematics, but needs help from a psychologist to find direction in his life and overcome his deep-seated emotional trauma and defense mechanisms."},
        {"title": "La La Land", "genre": "Musical, Romance", "year": 2016, "plot": "While navigating their careers in Los Angeles, a pianist and an actress fall in love while attempting to reconcile their aspirations for the future with their evolving relationship."},
        {"title": "The Shawshank Redemption", "genre": "Drama", "year": 1994, "plot": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency. An innocent banker finds hope in the bleakest of places."},
        {"title": "Blade Runner 2049", "genre": "Sci-Fi, Mystery", "year": 2017, "plot": "Young Blade Runner K's discovery of a long-buried secret leads him to track down former Blade Runner Rick Deckard, who's been missing for thirty years. The discovery could plunge what's left of society into chaos."},
        {"title": "Knives Out", "genre": "Mystery, Comedy", "year": 2019, "plot": "A detective investigates the death of a patriarch of an eccentric, combative family. Everyone is a suspect as he sifts through a web of red herrings and self-serving lies to uncover the truth."},
        {"title": "Spider-Man: Into the Spider-Verse", "genre": "Animation, Action", "year": 2018, "plot": "Teen Miles Morales becomes the Spider-Man of his universe, and must join with five spider-powered individuals from other dimensions to stop a threat for all realities."},
    ]

    df = pd.DataFrame(movies)
    df.to_csv("movies.csv", index=False)
    print("movies.csv generated successfully with 20 movies.")

if __name__ == "__main__":
    create_mock_movie_data()
