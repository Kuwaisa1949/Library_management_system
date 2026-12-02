from app.models.book import Book
from app.library import Library


def create_library():
    library = Library()

 # ---------- Fantasy ----------
    library.add_book(Book(
    "F101",
    "Harry Potter and the Philosopher's Stone",
    "J.K. Rowling",
    "Fantasy",
    1997,
    "A young wizard discovers his magical identity and attends a school of witchcraft and wizardry, where he experiences friendship, mystery and adventure."
))
    
    library.add_book(Book(
        "F102",
        "Harry Potter and the Chamber of Secrets",
        "J.K. Rowling",
        "Fantasy",
        1998,
        "Harry returns to Hogwarts and investigates mysterious attacks connected to a hidden chamber and an ancient secret."
        ))
    library.add_book(Book(
        "F103",
        "The Hobbit",
        "J.R.R. Tolkien",
        "Fantasy",
        1937,
        "Bilbo Baggins joins a group of dwarves on a dangerous adventure to reclaim their lost kingdom and treasure."
        ))
    library.add_book(Book(
        "F104",
        "The Fellowship of the Ring",
        "J.R.R. Tolkien", 
        "Fantasy", 
        1954,
        "Frodo begins a journey to destroy a powerful ring while facing dark forces and forming an unlikely fellowship."
        ))
    library.add_book(Book(
        "F105",
        "The Two Towers",
        "J.R.R. Tolkien",
        "Fantasy",
        1954,
        "The fellowship is separated as its members face battles, difficult journeys and growing threats across Middle-earth."
        ))
    library.add_book(Book(
        "F106", 
        "The Return of the King",
        "J.R.R. Tolkien",
        "Fantasy",
        1955,
        "The final struggle for Middle-earth unfolds as the forces of good confront the dark power of Sauron."
        ))
    
    library.add_book(Book(
        "F107",
        "The Lion, the Witch and the Wardrobe",
        "C.S. Lewis",
        "Fantasy",
        1950,
        "Four children enter a magical world through a wardrobe and encounter a kingdom trapped in eternal winter."
        ))
    
    library.add_book(Book(
        "F108",
        "Eragon",
        "Christopher Paolini",
        "Fantasy", 
        2002,
        "A young farm boy discovers a dragon egg and becomes involved in a world of dragons, magic and rebellion."
        ))
    library.add_book(Book(
        "F109", 
        "Percy Jackson and the Lightning Thief",
        "Rick Riordan",
        "Fantasy", 
        2005,
        "A teenager discovers he is connected to Greek mythology and embarks on a quest involving gods and monsters."
        ))
    library.add_book(Book(
        "F110",
        "A Game of Thrones",
        "George R.R. Martin",
        "Fantasy",
        1996,
        "Noble families compete for power in a dangerous kingdom filled with political conflict, ancient mysteries and fantasy."
        ))

    # ---------- Classics ----------
    library.add_book(Book(
        "C101", "Pride and Prejudice", "Jane Austen", "Classic", 1813,
        "A romantic story exploring love, marriage, social class, family expectations and misunderstandings in English society."
    ))

    library.add_book(Book(
        "C102", "Jane Eyre", "Charlotte Bronte", "Classic", 1847,
        "A young woman's journey through hardship, independence, love and personal identity while working as a governess."
    ))

    library.add_book(Book(
        "C103", "Wuthering Heights", "Emily Bronte", "Classic", 1847,
        "A dramatic story of intense love, jealousy, revenge and family conflict set in the Yorkshire countryside."
    ))

    library.add_book(Book(
        "C104", "Great Expectations", "Charles Dickens", "Classic", 1861,
        "An orphan named Pip dreams of becoming a gentleman while discovering love, ambition, wealth and unexpected truths."
    ))

    library.add_book(Book(
        "C105", "Oliver Twist", "Charles Dickens", "Classic", 1838,
        "A young orphan faces poverty and hardship while searching for kindness, belonging and a better life in London."
    ))

    library.add_book(Book(
        "C106", "Moby Dick", "Herman Melville", "Classic", 1851,
        "A sailor joins a whaling voyage led by Captain Ahab, whose obsession with a giant white whale drives the journey."
    ))

    library.add_book(Book(
        "C107", "The Adventures of Tom Sawyer", "Mark Twain", "Classic", 1876,
        "A mischievous boy experiences childhood adventures, friendship, exploration and mystery in a small American town."
    ))

    library.add_book(Book(
        "C108", "Little Women", "Louisa May Alcott", "Classic", 1868,
        "Four sisters grow up together while navigating family relationships, personal ambitions, friendship and love."
    ))

    library.add_book(Book(
        "C109", "The Picture of Dorian Gray", "Oscar Wilde", "Classic", 1890,
        "A young man becomes obsessed with beauty and pleasure while a mysterious portrait reflects the consequences of his choices."
    ))

    library.add_book(Book(
        "C110", "Frankenstein", "Mary Shelley", "Classic", 1818,
        "A scientist creates an artificial living being, leading to questions about ambition, responsibility, isolation and humanity."
    ))

    # ---------- Mystery / Thriller ----------
    library.add_book(Book(
        "M101", "Murder on the Orient Express", "Agatha Christie", "Mystery", 1934,
        "A famous detective investigates a murder aboard a luxury train, where every passenger has a possible motive and a hidden secret."
    ))

    library.add_book(Book(
        "M102", "And Then There Were None", "Agatha Christie", "Mystery", 1939,
        "Ten strangers arrive on an isolated island and become involved in a mysterious series of events connected to their pasts."
    ))

    library.add_book(Book(
        "M103", "The ABC Murders", "Agatha Christie", "Mystery", 1936,
        "Detective Hercule Poirot investigates a series of murders connected by alphabetical clues and a mysterious criminal."
    ))

    library.add_book(Book(
        "M104", "The Hound of the Baskervilles", "Arthur Conan Doyle", "Mystery", 1902,
        "Sherlock Holmes investigates a mysterious family legend involving a frightening hound and unexplained events on a remote estate."
    ))

    library.add_book(Book(
        "M105", "The Girl with the Dragon Tattoo", "Stieg Larsson", "Thriller", 2005,
        "A journalist and a skilled computer hacker investigate a decades-old disappearance involving a wealthy family and dark secrets."
    ))

    library.add_book(Book(
        "M106", "Gone Girl", "Gillian Flynn", "Thriller", 2012,
        "A woman's disappearance creates suspicion around her husband, revealing secrets, manipulation and unexpected twists in their marriage."
    ))

    library.add_book(Book(
        "M107", "The Silent Patient", "Alex Michaelides", "Thriller", 2019,
        "A psychological thriller about a woman who stops speaking after a shocking incident and the therapist determined to understand her silence."
    ))

    library.add_book(Book(
        "M108", "The Da Vinci Code", "Dan Brown", "Thriller", 2003,
        "A professor investigates a mysterious murder and follows hidden symbols, secret societies and historical puzzles across Europe."
    ))

    library.add_book(Book(
        "M109", "Angels and Demons", "Dan Brown", "Thriller", 2000,
        "A professor investigates a secret organization and follows scientific clues and historical mysteries during a dangerous race in Rome."
    ))

    library.add_book(Book(
        "M110", "Big Little Lies", "Liane Moriarty", "Thriller", 2014,
        "The lives of three women become connected through friendship, family conflicts, hidden secrets and a mysterious death."
    ))


    # ---------- Urdu Novels ----------
    library.add_book(Book(
        "U101", "Peer-e-Kamil", "Umera Ahmed", "Urdu Novel", 2004,
        "A story of spiritual transformation, faith, personal struggles and the search for truth through the lives of two individuals."
    ))

    library.add_book(Book(
        "U102", "Aab-e-Hayat", "Umera Ahmed", "Urdu Novel", 2014,
        "A continuation of Peer-e-Kamil exploring married life, faith, family responsibilities, personal growth and spiritual values."
    ))

    library.add_book(Book(
        "U103", "Mushaf", "Nimra Ahmed", "Urdu Novel", 2011,
        "A young woman discovers the importance of faith, guidance and personal transformation through her connection with the Quran."
    ))

    library.add_book(Book(
        "U104", "Jannat Kay Pattay", "Nimra Ahmed", "Urdu Novel", 2012,
        "A story combining mystery, suspense, travel, relationships and personal growth with themes of faith and identity."
    ))

    library.add_book(Book(
        "U105", "Namal", "Nimra Ahmed", "Urdu Novel", 2017,
        "A complex story involving family relationships, crime, investigation, suspense, justice and unexpected connections."
    ))

    library.add_book(Book(
        "U106", "Haalim", "Nimra Ahmed", "Urdu Novel", 2018,
        "A suspenseful story involving time travel, historical events, political intrigue, mystery and personal relationships."
    ))

    library.add_book(Book(
        "U107", "Amarbail", "Umera Ahmed", "Urdu Novel", 2003,
        "A dramatic story exploring love, ambition, family relationships, emotional struggles and the consequences of difficult choices."
    ))

    library.add_book(Book(
        "U108", "La Hasil", "Umera Ahmed", "Urdu Novel", 2001,
        "A story about faith, material desires, spiritual awareness, personal struggles and the search for meaningful happiness."
    ))

    library.add_book(Book(
        "U109", "Raja Gidh", "Bano Qudsia", "Urdu Novel", 1981,
        "A philosophical novel exploring human psychology, forbidden love, morality, greed and the relationship between human nature and spirituality."
    ))

    library.add_book(Book(
        "U110", "Alipur Ka Aili", "Mumtaz Mufti", "Urdu Novel", 1961,
        "An autobiographical novel exploring childhood, family life, personal experiences, relationships and the development of human identity."
    ))


    # ---------- Dystopian ----------
    library.add_book(Book(
        "D101", "1984", "George Orwell", "Dystopian", 1949,
        "A society lives under constant government surveillance, strict control, propaganda and manipulation of information, exploring freedom and individual identity."
    ))

    library.add_book(Book(
        "D102", "Animal Farm", "George Orwell", "Dystopian", 1945,
        "Farm animals overthrow their human owner to create an equal society, but political power, corruption and manipulation gradually change their revolution."
    ))

    library.add_book(Book(
        "D103", "Brave New World", "Aldous Huxley", "Dystopian", 1932,
        "A technologically advanced society maintains order through conditioning, artificial happiness, consumerism and strict social control."
    ))

    library.add_book(Book(
        "D104", "Fahrenheit 451", "Ray Bradbury", "Dystopian", 1953,
        "In a society where books are forbidden and independent thinking is discouraged, a fireman begins questioning censorship and conformity."
    ))

    library.add_book(Book(
        "D105", "The Hunger Games", "Suzanne Collins", "Dystopian", 2008,
        "A teenage girl enters a televised survival competition controlled by an authoritarian government, exploring inequality, courage and resistance."
    ))

    library.add_book(Book(
        "D106", "Catching Fire", "Suzanne Collins", "Dystopian", 2009,
        "After surviving the Hunger Games, Katniss becomes a symbol of growing rebellion against an oppressive government."
    ))

    library.add_book(Book(
        "D107", "Mockingjay", "Suzanne Collins", "Dystopian", 2010,
        "Katniss becomes the face of a rebellion as different districts unite against political oppression, war and the struggle for freedom."
    ))

    library.add_book(Book(
        "D108", "The Giver", "Lois Lowry", "Dystopian", 1993,
        "A young boy discovers the hidden truths of a seemingly perfect society where memories, emotions and individual choices are controlled."
    ))

    library.add_book(Book(
        "D109", "Divergent", "Veronica Roth", "Dystopian", 2011,
        "In a society divided into personality-based groups, a young girl discovers she does not fit into one category and uncovers dangerous secrets."
    ))

    library.add_book(Book(
        "D110", "The Maze Runner", "James Dashner", "Dystopian", 2009,
        "A teenage boy wakes up in a mysterious maze surrounded by other young people and must uncover its secrets to find a way out."
    ))


    return library
