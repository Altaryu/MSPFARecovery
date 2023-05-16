# MSPFARecovery
A repository for the contribution I made to the recovery of the MSPFA website.

MSPFA.py contains the code that was used for retrieving page data, MSPFATestCalls.py contains test code made to test functionality.

MSPFA.py has 3 sections of code, the first was used to retrieve data from user profiles, the second was used to retrieve data from story banners on the homepage, and the third was used to retrieve story data from the story pages.

UserMetadata.json objects contain the user id ('u'), title (author username), image (profile image), description (profile description) and timestamp (timestamp of the capture from Wayback Machine the data came from); if the description is empty, that field will be left out of the object.

HomepageMetadata.json objects contain the story id (id), title (story title), banner image, and timestamp; if the title is empty, that field will be left out of the object; if there are multiple banners on the page, they will all be encompased in the same object; if the banner does not contain valid metadata, the parameters of the corresponding urls query string will be contained in the object.

StoryMetadata.json objects contain the corresponding url, the story id ('s'), title (story title), author (author username), image (story thumbnail), description (story description), and timestamp; if the description is empty, that field will be left out of the object.
