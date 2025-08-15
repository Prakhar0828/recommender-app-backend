#!/usr/bin/env python3
"""
Database seeding script for Movie Recommendation API
Populates the database with sample movie data for testing and development
"""

import sqlite3
import os
import sys
from datetime import datetime

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from app.database import get_sync_connection, close_sync_connection


def create_tables(conn):
    """Create the movies table if it doesn't exist"""
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(255) NOT NULL,
            genre VARCHAR(100) NOT NULL,
            year INTEGER NOT NULL,
            rating DECIMAL(3,1) NOT NULL,
            description TEXT NOT NULL,
            poster_url VARCHAR(500),
            director VARCHAR(255),
            cast VARCHAR(500),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create indexes for better performance
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_movies_title ON movies(title)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_movies_genre ON movies(genre)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_movies_year ON movies(year)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_movies_rating ON movies(rating)")
    
    conn.commit()
    print("✅ Database tables and indexes created")


def clear_existing_data(conn):
    """Clear existing movie data"""
    cursor = conn.cursor()
    cursor.execute("DELETE FROM movies")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='movies'")
    conn.commit()
    print("✅ Existing data cleared")


def get_sample_movies():
    """Return a comprehensive list of sample movies"""
    return [
        # Action Movies
        {
            "title": "The Matrix",
            "genre": "Action",
            "year": 1999,
            "rating": 8.7,
            "description": "A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.",
            "poster_url": "https://via.placeholder.com/300x450/000000/FFFFFF?text=The+Matrix",
            "director": "Lana Wachowski, Lilly Wachowski",
            "cast": "Keanu Reeves, Laurence Fishburne, Carrie-Anne Moss"
        },
        {
            "title": "Mad Max: Fury Road",
            "genre": "Action",
            "year": 2015,
            "rating": 8.1,
            "description": "In a post-apocalyptic wasteland, a woman rebels against a tyrannical ruler in search for her homeland with the aid of a group of female prisoners.",
            "poster_url": "https://via.placeholder.com/300x450/FF6B35/FFFFFF?text=Mad+Max",
            "director": "George Miller",
            "cast": "Tom Hardy, Charlize Theron, Nicholas Hoult"
        },
        {
            "title": "John Wick",
            "genre": "Action",
            "year": 2014,
            "rating": 7.4,
            "description": "An ex-hit-man comes out of retirement to track down the gangsters that took everything from him.",
            "poster_url": "https://via.placeholder.com/300x450/2C2C2C/FFFFFF?text=John+Wick",
            "director": "Chad Stahelski",
            "cast": "Keanu Reeves, Michael Nyqvist, Alfie Allen"
        },
        {
            "title": "Mission: Impossible - Fallout",
            "genre": "Action",
            "year": 2018,
            "rating": 7.7,
            "description": "Ethan Hunt and his IMF team, along with some familiar allies, race against time after a mission gone wrong.",
            "poster_url": "https://via.placeholder.com/300x450/1E3A8A/FFFFFF?text=Mission+Impossible",
            "director": "Christopher McQuarrie",
            "cast": "Tom Cruise, Henry Cavill, Ving Rhames"
        },
        {
            "title": "Black Panther",
            "genre": "Action",
            "year": 2018,
            "rating": 7.3,
            "description": "T'Challa, heir to the hidden but advanced kingdom of Wakanda, must step forward to lead his people into a new future.",
            "poster_url": "https://via.placeholder.com/300x450/1F2937/FFFFFF?text=Black+Panther",
            "director": "Ryan Coogler",
            "cast": "Chadwick Boseman, Michael B. Jordan, Lupita Nyong'o"
        },
        
        # Comedy Movies
        {
            "title": "The Hangover",
            "genre": "Comedy",
            "year": 2009,
            "rating": 7.7,
            "description": "Three friends wake up from a bachelor party in Las Vegas, with no memory of the previous night and the bachelor missing.",
            "poster_url": "https://via.placeholder.com/300x450/F59E0B/FFFFFF?text=The+Hangover",
            "director": "Todd Phillips",
            "cast": "Zach Galifianakis, Bradley Cooper, Ed Helms"
        },
        {
            "title": "Superbad",
            "genre": "Comedy",
            "year": 2007,
            "rating": 7.6,
            "description": "Two co-dependent high school seniors are forced to deal with separation anxiety after their plan to stage a booze-soaked party goes awry.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Superbad",
            "director": "Greg Mottola",
            "cast": "Jonah Hill, Michael Cera, Christopher Mintz-Plasse"
        },
        {
            "title": "Bridesmaids",
            "genre": "Comedy",
            "year": 2011,
            "rating": 6.8,
            "description": "Competition between the maid of honor and a bridesmaid, over who is the bride's best friend, threatens to upend the life of an out-of-work pastry chef.",
            "poster_url": "https://via.placeholder.com/300x450/EC4899/FFFFFF?text=Bridesmaids",
            "director": "Paul Feig",
            "cast": "Kristen Wiig, Maya Rudolph, Rose Byrne"
        },
        {
            "title": "Deadpool",
            "genre": "Comedy",
            "year": 2016,
            "rating": 8.0,
            "description": "A wisecracking mercenary gets experimented on and becomes immortal but ugly, and sets out to track down the man who ruined his looks.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Deadpool",
            "director": "Tim Miller",
            "cast": "Ryan Reynolds, Morena Baccarin, T.J. Miller"
        },
        {
            "title": "Shaun of the Dead",
            "genre": "Comedy",
            "year": 2004,
            "rating": 7.9,
            "description": "A man decides to turn his moribund life around by winning back his ex-girlfriend, reconciling his relationship with his mother, and dealing with an entire community that has returned from the dead to eat the living.",
            "poster_url": "https://via.placeholder.com/300x450/6B7280/FFFFFF?text=Shaun+of+the+Dead",
            "director": "Edgar Wright",
            "cast": "Simon Pegg, Nick Frost, Kate Ashfield"
        },
        
        # Drama Movies
        {
            "title": "The Shawshank Redemption",
            "genre": "Drama",
            "year": 1994,
            "rating": 9.3,
            "description": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
            "poster_url": "https://via.placeholder.com/300x450/1F2937/FFFFFF?text=Shawshank",
            "director": "Frank Darabont",
            "cast": "Tim Robbins, Morgan Freeman, Bob Gunton"
        },
        {
            "title": "Forrest Gump",
            "genre": "Drama",
            "year": 1994,
            "rating": 8.8,
            "description": "The presidencies of Kennedy and Johnson, the Vietnam War, the Watergate scandal and other historical events unfold from the perspective of an Alabama man with an IQ of 75.",
            "poster_url": "https://via.placeholder.com/300x450/059669/FFFFFF?text=Forrest+Gump",
            "director": "Robert Zemeckis",
            "cast": "Tom Hanks, Robin Wright, Gary Sinise"
        },
        {
            "title": "The Green Mile",
            "genre": "Drama",
            "year": 1999,
            "rating": 8.6,
            "description": "The lives of guards on Death Row are affected by one of their charges: a black man accused of child murder and rape, yet who has a mysterious gift.",
            "poster_url": "https://via.placeholder.com/300x450/059669/FFFFFF?text=Green+Mile",
            "director": "Frank Darabont",
            "cast": "Tom Hanks, Michael Clarke Duncan, David Morse"
        },
        {
            "title": "Schindler's List",
            "genre": "Drama",
            "year": 1993,
            "rating": 8.9,
            "description": "In German-occupied Poland during World War II, industrialist Oskar Schindler gradually becomes concerned for his Jewish workforce after witnessing their persecution by the Nazis.",
            "poster_url": "https://via.placeholder.com/300x450/000000/FFFFFF?text=Schindler's+List",
            "director": "Steven Spielberg",
            "cast": "Liam Neeson, Ralph Fiennes, Ben Kingsley"
        },
        {
            "title": "12 Angry Men",
            "genre": "Drama",
            "year": 1957,
            "rating": 8.9,
            "description": "A jury holdout attempts to prevent a miscarriage of justice by forcing his colleagues to reconsider the evidence.",
            "poster_url": "https://via.placeholder.com/300x450/374151/FFFFFF?text=12+Angry+Men",
            "director": "Sidney Lumet",
            "cast": "Henry Fonda, Lee J. Cobb, Martin Balsam"
        },
        
        # Sci-Fi Movies
        {
            "title": "Inception",
            "genre": "Sci-Fi",
            "year": 2010,
            "rating": 8.8,
            "description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
            "poster_url": "https://via.placeholder.com/300x450/1E40AF/FFFFFF?text=Inception",
            "director": "Christopher Nolan",
            "cast": "Leonardo DiCaprio, Joseph Gordon-Levitt, Ellen Page"
        },
        {
            "title": "Interstellar",
            "genre": "Sci-Fi",
            "year": 2014,
            "rating": 8.6,
            "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
            "poster_url": "https://via.placeholder.com/300x450/1E40AF/FFFFFF?text=Interstellar",
            "director": "Christopher Nolan",
            "cast": "Matthew McConaughey, Anne Hathaway, Jessica Chastain"
        },
        {
            "title": "Blade Runner 2049",
            "genre": "Sci-Fi",
            "year": 2017,
            "rating": 8.0,
            "description": "A young blade runner's discovery of a long-buried secret leads him to track down former blade runner Rick Deckard, who's been missing for thirty years.",
            "poster_url": "https://via.placeholder.com/300x450/1E40AF/FFFFFF?text=Blade+Runner",
            "director": "Denis Villeneuve",
            "cast": "Ryan Gosling, Harrison Ford, Ana de Armas"
        },
        {
            "title": "Arrival",
            "genre": "Sci-Fi",
            "year": 2016,
            "rating": 7.9,
            "description": "A linguist works with the military to communicate with alien lifeforms after twelve mysterious spacecraft appear around the world.",
            "poster_url": "https://via.placeholder.com/300x450/1E40AF/FFFFFF?text=Arrival",
            "director": "Denis Villeneuve",
            "cast": "Amy Adams, Jeremy Renner, Forest Whitaker"
        },
        {
            "title": "Ex Machina",
            "genre": "Sci-Fi",
            "year": 2014,
            "rating": 7.7,
            "description": "A young programmer is selected to participate in a ground-breaking experiment in synthetic intelligence by evaluating the human qualities of a highly advanced humanoid A.I.",
            "poster_url": "https://via.placeholder.com/300x450/1E40AF/FFFFFF?text=Ex+Machina",
            "director": "Alex Garland",
            "cast": "Alicia Vikander, Domhnall Gleeson, Oscar Isaac"
        },
        
        # Horror Movies
        {
            "title": "The Shining",
            "genre": "Horror",
            "year": 1980,
            "rating": 8.4,
            "description": "A family heads to an isolated hotel for the winter where a sinister presence influences the father into violence, while his psychic son sees horrific forebodings from both past and future.",
            "poster_url": "https://via.placeholder.com/300x450/7C2D12/FFFFFF?text=The+Shining",
            "director": "Stanley Kubrick",
            "cast": "Jack Nicholson, Shelley Duvall, Danny Lloyd"
        },
        {
            "title": "Hereditary",
            "genre": "Horror",
            "year": 2018,
            "rating": 7.3,
            "description": "A grieving family is haunted by tragic and disturbing occurrences.",
            "poster_url": "https://via.placeholder.com/300x450/7C2D12/FFFFFF?text=Hereditary",
            "director": "Ari Aster",
            "cast": "Toni Collette, Milly Shapiro, Gabriel Byrne"
        },
        {
            "title": "Get Out",
            "genre": "Horror",
            "year": 2017,
            "rating": 7.7,
            "description": "A young African-American visits his white girlfriend's parents for the weekend, where his simmering uneasiness about their reception of him eventually reaches a boiling point.",
            "poster_url": "https://via.placeholder.com/300x450/7C2D12/FFFFFF?text=Get+Out",
            "director": "Jordan Peele",
            "cast": "Daniel Kaluuya, Allison Williams, Bradley Whitford"
        },
        {
            "title": "A Quiet Place",
            "genre": "Horror",
            "year": 2018,
            "rating": 7.5,
            "description": "In a post-apocalyptic world, a family is forced to live in silence while hiding from monsters with ultra-sensitive hearing.",
            "poster_url": "https://via.placeholder.com/300x450/7C2D12/FFFFFF?text=A+Quiet+Place",
            "director": "John Krasinski",
            "cast": "Emily Blunt, John Krasinski, Millicent Simmonds"
        },
        {
            "title": "The Babadook",
            "genre": "Horror",
            "year": 2014,
            "rating": 6.8,
            "description": "A single mother, plagued by the violent death of her husband, battles with her son's fear of a monster lurking in the house, but soon discovers a sinister presence all around her.",
            "poster_url": "https://via.placeholder.com/300x450/7C2D12/FFFFFF?text=The+Babadook",
            "director": "Jennifer Kent",
            "cast": "Essie Davis, Noah Wiseman, Daniel Henshall"
        },
        
        # Romance Movies
        {
            "title": "The Notebook",
            "genre": "Romance",
            "year": 2004,
            "rating": 7.8,
            "description": "A poor yet passionate young man falls in love with a rich young woman, giving her a sense of freedom, but they are soon separated because of their social differences.",
            "poster_url": "https://via.placeholder.com/300x450/EC4899/FFFFFF?text=The+Notebook",
            "director": "Nick Cassavetes",
            "cast": "Ryan Gosling, Rachel McAdams, James Garner"
        },
        {
            "title": "La La Land",
            "genre": "Romance",
            "year": 2016,
            "rating": 8.0,
            "description": "While navigating their careers in Los Angeles, a pianist and an actress fall in love while attempting to reconcile their aspirations for the future.",
            "poster_url": "https://via.placeholder.com/300x450/EC4899/FFFFFF?text=La+La+Land",
            "director": "Damien Chazelle",
            "cast": "Ryan Gosling, Emma Stone, John Legend"
        },
        {
            "title": "500 Days of Summer",
            "genre": "Romance",
            "year": 2009,
            "rating": 7.7,
            "description": "After being dumped by the girl he believes to be his soulmate, hopeless romantic Tom Hansen reflects on their relationship to try and figure out where things went wrong.",
            "poster_url": "https://via.placeholder.com/300x450/EC4899/FFFFFF?text=500+Days",
            "director": "Marc Webb",
            "cast": "Joseph Gordon-Levitt, Zooey Deschanel, Geoffrey Arend"
        },
        {
            "title": "Eternal Sunshine of the Spotless Mind",
            "genre": "Romance",
            "year": 2004,
            "rating": 8.3,
            "description": "When their relationship turns sour, a couple undergoes a medical procedure to have each other erased from their memories.",
            "poster_url": "https://via.placeholder.com/300x450/EC4899/FFFFFF?text=Eternal+Sunshine",
            "director": "Michel Gondry",
            "cast": "Jim Carrey, Kate Winslet, Tom Wilkinson"
        },
        {
            "title": "Before Sunrise",
            "genre": "Romance",
            "year": 1995,
            "rating": 8.1,
            "description": "A young man and woman meet on a train in Europe, and wind up spending one evening together in Vienna. Unfortunately, both know that this will probably be their only night together.",
            "poster_url": "https://via.placeholder.com/300x450/EC4899/FFFFFF?text=Before+Sunrise",
            "director": "Richard Linklater",
            "cast": "Ethan Hawke, Julie Delpy, Andrea Eckert"
        },
        
        # Thriller Movies
        {
            "title": "Gone Girl",
            "genre": "Thriller",
            "year": 2014,
            "rating": 8.1,
            "description": "With his wife's disappearance having become the focus of an intense media circus, a man sees the spotlight turned on him when it's suspected that he may not be innocent.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Gone+Girl",
            "director": "David Fincher",
            "cast": "Ben Affleck, Rosamund Pike, Neil Patrick Harris"
        },
        {
            "title": "Prisoners",
            "genre": "Thriller",
            "year": 2013,
            "rating": 8.1,
            "description": "When Keller Dover's daughter and her friend go missing, he takes matters into his own hands as the police pursue multiple leads and the pressure mounts.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Prisoners",
            "director": "Denis Villeneuve",
            "cast": "Hugh Jackman, Jake Gyllenhaal, Viola Davis"
        },
        {
            "title": "Zodiac",
            "genre": "Thriller",
            "year": 2007,
            "rating": 7.7,
            "description": "Between 1968 and 1983, a San Francisco cartoonist becomes an amateur detective obsessed with tracking down the Zodiac Killer, an unidentified individual who terrorizes Northern California.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Zodiac",
            "director": "David Fincher",
            "cast": "Jake Gyllenhaal, Robert Downey Jr., Mark Ruffalo"
        },
        {
            "title": "The Silence of the Lambs",
            "genre": "Thriller",
            "year": 1991,
            "rating": 8.6,
            "description": "A young F.B.I. cadet must receive the help of an incarcerated and manipulative killer to help catch another serial killer, a madman who skins his victims.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Silence+of+the+Lambs",
            "director": "Jonathan Demme",
            "cast": "Jodie Foster, Anthony Hopkins, Scott Glenn"
        },
        {
            "title": "Se7en",
            "genre": "Thriller",
            "year": 1995,
            "rating": 8.6,
            "description": "Two detectives, a rookie and a veteran, hunt a serial killer who uses the seven deadly sins as his motives.",
            "poster_url": "https://via.placeholder.com/300x450/DC2626/FFFFFF?text=Se7en",
            "director": "David Fincher",
            "cast": "Morgan Freeman, Brad Pitt, Kevin Spacey"
        },
        
        # Animation Movies
        {
            "title": "Spirited Away",
            "genre": "Animation",
            "year": 2001,
            "rating": 8.6,
            "description": "During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits, where humans are changed into beasts.",
            "poster_url": "https://via.placeholder.com/300x450/8B5CF6/FFFFFF?text=Spirited+Away",
            "director": "Hayao Miyazaki",
            "cast": "Daveigh Chase, Suzanne Pleshette, Miyu Irino"
        },
        {
            "title": "Spider-Man: Into the Spider-Verse",
            "genre": "Animation",
            "year": 2018,
            "rating": 8.4,
            "description": "Teen Miles Morales becomes the Spider-Man of his universe, and must join with five spider-powered individuals from other dimensions to stop a threat for all realities.",
            "poster_url": "https://via.placeholder.com/300x450/8B5CF6/FFFFFF?text=Spider-Verse",
            "director": "Bob Persichetti, Peter Ramsey, Rodney Rothman",
            "cast": "Shameik Moore, Jake Johnson, Hailee Steinfeld"
        },
        {
            "title": "Coco",
            "genre": "Animation",
            "year": 2017,
            "rating": 8.4,
            "description": "Aspiring musician Miguel, confronted with his family's ancestral ban on music, enters the Land of the Dead to work out the mystery.",
            "poster_url": "https://via.placeholder.com/300x450/8B5CF6/FFFFFF?text=Coco",
            "director": "Lee Unkrich, Adrian Molina",
            "cast": "Anthony Gonzalez, Gael García Bernal, Benjamin Bratt"
        },
        {
            "title": "WALL-E",
            "genre": "Animation",
            "year": 2008,
            "rating": 8.4,
            "description": "In the distant future, a small waste-collecting robot inadvertently embarks on a space journey that will ultimately decide the fate of mankind.",
            "poster_url": "https://via.placeholder.com/300x450/8B5CF6/FFFFFF?text=WALL-E",
            "director": "Andrew Stanton",
            "cast": "Ben Burtt, Elissa Knight, Jeff Garlin"
        },
        {
            "title": "The Lion King",
            "genre": "Animation",
            "year": 1994,
            "rating": 8.5,
            "description": "Lion prince Simba and his father are targeted by his bitter uncle, who wants to ascend the throne himself.",
            "poster_url": "https://via.placeholder.com/300x450/8B5CF6/FFFFFF?text=Lion+King",
            "director": "Roger Allers, Rob Minkoff",
            "cast": "Matthew Broderick, Jeremy Irons, James Earl Jones"
        }
    ]


def insert_movies(conn, movies):
    """Insert movies into the database"""
    cursor = conn.cursor()
    
    for movie in movies:
        cursor.execute("""
            INSERT INTO movies (title, genre, year, rating, description, poster_url, director, cast)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            movie["title"],
            movie["genre"],
            movie["year"],
            movie["rating"],
            movie["description"],
            movie["poster_url"],
            movie["director"],
            movie["cast"]
        ))
    
    conn.commit()
    print(f"✅ {len(movies)} movies inserted successfully")


def verify_data(conn):
    """Verify the inserted data"""
    cursor = conn.cursor()
    
    # Count total movies
    cursor.execute("SELECT COUNT(*) FROM movies")
    total_movies = cursor.fetchone()[0]
    
    # Count by genre
    cursor.execute("SELECT genre, COUNT(*) FROM movies GROUP BY genre ORDER BY genre")
    genre_counts = cursor.fetchall()
    
    print(f"\n📊 Database Verification:")
    print(f"Total movies: {total_movies}")
    print("\nMovies by genre:")
    for genre, count in genre_counts:
        print(f"  {genre}: {count} movies")
    
    # Show sample movies
    cursor.execute("SELECT title, genre, year, rating FROM movies ORDER BY RANDOM() LIMIT 5")
    sample_movies = cursor.fetchall()
    
    print(f"\n🎬 Sample movies:")
    for title, genre, year, rating in sample_movies:
        print(f"  {title} ({year}) - {genre} - Rating: {rating}")


def main():
    """Main seeding function"""
    print("🎬 Movie Recommendation API - Database Seeding")
    print("=" * 50)
    
    try:
        # Get database connection
        conn = get_sync_connection()
        print("✅ Database connection established")
        
        # Create tables
        create_tables(conn)
        
        # Clear existing data
        clear_existing_data(conn)
        
        # Get sample movies
        movies = get_sample_movies()
        print(f"📝 Found {len(movies)} movies to insert")
        
        # Insert movies
        insert_movies(conn, movies)
        
        # Verify data
        verify_data(conn)
        
        print("\n🎉 Database seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during seeding: {str(e)}")
        sys.exit(1)
    
    finally:
        # Close connection
        close_sync_connection()
        print("✅ Database connection closed")


if __name__ == "__main__":
    main() 