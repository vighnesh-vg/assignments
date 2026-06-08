"""
Assignment copied from: 7_March.pdf

07/03/2026
Assignment Name: KNN in Real Life
Description: Explain Netflix-like recommendations using KNN and create a
small similarity example.

KNN in Real Life
Explanation
K-Nearest Neighbors (KNN) is used in recommendation systems to find users who have
similar preferences. Platforms like Netflix compare a user’s movie ratings with other users.
The algorithm identifies the K most similar users (neighbors) based on their tastes. Movies
liked by those similar users are then recommended to the target user.
For example, if two users watch and rate similar movies, the system assumes they have
similar interests. If one user watches a movie that the other has not seen yet, the system
may recommend that movie.

Small Similarity Example
User Action Comedy Drama
User A 5 3 4
User B 4 3 5
User C 2 5 1

Suppose User A wants recommendations.
• Compare User A with others.
• User B has very similar ratings to User A.
• User C has very different ratings.
So User B becomes the nearest neighbor of User A.
If User B liked a movie that User A has not watched, the system will recommend that movie
to User A.
"""


# This assignment is theory/written work, so the PDF content is preserved above.
def main():
    pass


if __name__ == "__main__":
    main()
