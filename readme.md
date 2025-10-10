# Project: Chai (Chat + AI)

This repository contains the source code for the "Chai" command-line AI chat application, developed as part of the DBT230 course.

## Author

**Name:** Juan Cruz

## Lab 1: Flat-File Persistence

This lab focuses on building the foundational persistence layer using a simple flat-file (JSON) system. The goal is to establish a performance baseline for file I/O operations, which will serve as a benchmark for subsequent labs involving more advanced database technologies.

## Questions

1. What are two different designs you contemplated for your multiple conversations implementation?
    I originally wanted to use regex to see if the start of the key (the conversationID) was similar to the conversationID made by the current user. After you get a list of matches you get the user to choose one and then look up the key with the index of the choice to find the path. I also considered using a UUID at the end and searching based off that but then I would need a seed of sorts from the user so i scratched that pretty quick.
2. A vibe coder wants to make a quick MVP (minimum viable product) over the weekend that handles chat threads with AI models. Do you recommend using JSON files for persistence? Why?
    I would, because its really quick and pretty simple like it's really just python dictionarys and saving it is just as simple
3. You are interviewing at OpenAI. The interviewer asks if you would use raw JSON files to store user chats or if you would use a database or other form of persistence and to explain your choice. How would you reply?
    I personally for an actual large project would use a database mainly due to scaling and also security. I feel like raw json files that are ment to be read by humans more easily is not the best way to store user data or chats
4. What did you notice about performance using this file storage method?
     I honestly didn't really pay attention to the preformence through out making it work but now that it's all done it seems pretty quick, like most all things are finished withing 1 hundreth of a second