# Project: Chai (Chat + AI)

This repository contains the source code for the "Chai" command-line AI chat application, developed as part of the DBT230 course.

## Author

**Name:** Juan Cruz

## Lab 1: Flat-File Persistence

This lab focuses on building the foundational persistence layer using a simple flat-file (JSON) system. The goal is to establish a performance baseline for file I/O operations, which will serve as a benchmark for subsequent labs involving more advanced database technologies.

## Run

Run the app with uv (it will create an environment and install dependencies as needed):

```bash
uv run main.py
```

Tip: set up your `.env` first (see section below) so the AI responses are enabled.

## AI Provider Configuration (.env)

Chai uses an OpenAI-compatible API for AI responses. Configure your credentials and provider via a local `.env` file at the project root.

Quick setup:

1. Copy the example env file to create your local config
   - macOS/Linux: `cp .env.example .env`
   - Windows (PowerShell): `Copy-Item .env.example .env`
2. Open `.env` and replace `OPENAI_KEY` with your real API key.
3. Optional: set `BASE_URL` to target a different OpenAI-compatible provider (e.g., `https://api.openai.com/v1`, `https://api.groq.com/openai/v1`, or a local server).
4. Optional: set `MODEL` (e.g., `gpt-4o-mini`, `gpt-4o`, `llama3.1:8b`). If unset, the app uses `OPENAI_MODEL` then a sensible default.

Notes:
- The app loads `.env` automatically on startup.
- If `OPENAI_KEY` is missing, the app will run but will print a helpful message instead of contacting the provider.
- Conversation history is stored under `data/` using flat files.

## Run

Run the app with uv (it will create an environment and install dependencies as needed):

```bash
uv run main.py
```

Tip: set up your `.env` first (see section below) so the AI responses are enabled.

## AI Provider Configuration (.env)

Chai uses an OpenAI-compatible API for AI responses. Configure your credentials and provider via a local `.env` file at the project root.

Quick setup:

1. Copy the example env file to create your local config
   - macOS/Linux: `cp .env.example .env`
   - Windows (PowerShell): `Copy-Item .env.example .env`
2. Open `.env` and replace `OPENAI_KEY` with your real API key.
3. Optional: set `BASE_URL` to target a different OpenAI-compatible provider (e.g., `https://api.openai.com/v1`, `https://api.groq.com/openai/v1`, or a local server).
4. Optional: set `MODEL` (e.g., `gpt-4o-mini`, `gpt-4o`, `llama3.1:8b`). If unset, the app uses `OPENAI_MODEL` then a sensible default.

Notes:
- The app loads `.env` automatically on startup.
- If `OPENAI_KEY` is missing, the app will run but will print a helpful message instead of contacting the provider.
- Conversation history is stored under `data/` using flat files.

## Questions

1. What are two different designs you contemplated for your multiple conversations implementation?
    I originally wanted to use regex to see if the start of the key (the conversationID) was similar to the conversationID made by the current user. After you get a list of matches you get the user to choose one and then look up the key with the index of the choice to find the path. I also considered using a UUID at the end and searching based off that but then I would need a seed of sorts from the user so i scratched that pretty quick.
2. A vibe coder wants to make a quick MVP (minimum viable product) over the weekend that handles chat threads with AI models. Do you recommend using JSON files for persistence? Why?
    I would, because its really quick and pretty simple like it's really just python dictionarys and saving it is just as simple
3. You are interviewing at OpenAI. The interviewer asks if you would use raw JSON files to store user chats or if you would use a database or other form of persistence and to explain your choice. How would you reply?
    I personally for an actual large project would use a database mainly due to scaling and also security. I feel like raw json files that are ment to be read by humans more easily is not the best way to store user data or chats
4. What did you notice about performance using this file storage method?
     I honestly didn't really pay attention to the preformence through out making it work but now that it's all done it seems pretty quick, like most all things are finished withing 1 hundreth of a second



## Lab 2 - Questions

1.Run performance_test.py and record the results. What did you observe about:
    How append times changed as the number of messages grew for flat files vs MongoDB?
        The gap shifted significantly, like when looking at the bulk test you see Flat File at 16x and then the test right after it's at 6x with the message pairs only going from 100 to 500
    The difference in read times for retrieving the full conversation?
        as expected the reads increase wiht the amount you are reading but i did notice that for the bulk reads that Mongo makes a pretty big jump from 0.0371s to 0.1039s while Flat File is a fraction  of that
    Explain why you see these performance characteristics.
        Besides the obvious that more data takes longer to load and read and such, you also have what is said lowing in the preformance text, at the scale we are at for this lab local storage is just faster becasue a db needs to connect using your internet and most modern devices can had pretty quick read and writes

2. In MongoDBManager, we use the $push operator in append_message(). Research what "atomic operations" means in the context of databases. Why is this important for a chat application where multiple messages might be added rapidly?
    This just means that all operations must be fuffiled or none will be. This is important in this specific case because he order these messages come in is important so if one comes first it has to stick before one after it can do so.

3. Imagine your chat application goes viral and now has 1 million users, each with an average of 10 conversation threads containing 500 messages each.

Compare how FlatFileManager and MongoDBManager would handle:

    Finding all threads for a specific user
        Just based off what is said in the scaling characteristics you would see a significat slow down from flat file (for each 10 messssages FFM slows 1.65x while MDB slows 1.06x)
    Loading a specific conversation
        Based off the random access it seems that Mongo is pretty consistent, obviously this would change a bit at this scale, but FlatFileManager jumps a fair bit. so when tooken to this scale i can only imaging the diffecence would be quite large
    Storage organization and file system limits
        I think as far as organization that are about the same, but the file system limits is where oyu run into issues. For one without FlatFileManager being ATOMIC you run a huge risk of losing all the information, but also just the shear amount of data that can be storge on a database like Mongo when compared to your local device it incomparable.


4.Currently, each conversation is stored as a single document with an embedded array of messages:

    {
      "_id": "user_123_work",
      "messages": [...]
    }
    An alternative design would be to store each message as its own     document:

    {
      "_id": "msg_001",
      "conversation_id": "user_123_work",
      "role": "user",
      "content": "Hello!",
      "timestamp": "..."
    }
    Describe:

        1. One advantage of the embedded messages design (what we currently    use)
            You can access the message log much faster as it is all found in a collection in the thread of the messages
        2. One advantage of the separate message documents design
            More easily find messages based of the contents in them. Like on my phone I can search something like 
            "whats the adress" to find an adress if i forgot who sent me the message, as you avoid having to enter the messages collection
        3. A scenario where you would choose the separate messages design  instead
            I think for something like Instagram where you have the ability to delete messages (even though they still save them) it would be
            benificial to have those messages all seperate so you can just remove the one document and not have to worry about indexing 
            an array or something like that.