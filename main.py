import time
import os
from db_wrappers.flat_file_manager import FlatFileManager


def main():
    """
    Main function to run the Chai AI chat application.
    Handles the REPL (Read-Eval-Print Loop) for user interaction.
    """
    print("Welcome to Chai!")
    user_id = input("Please enter your user ID to begin: ").lower()
    chat_id: int = 1

    # --- TODO 1: Instantiate the Database Wrapper ---
    # Create an instance of the FlatFileManager, passing the user_id to it.
    # This object will handle all our file reading and writing.
    # Specify the storage directory as "data"
    db_manager = FlatFileManager("data")

    # --- TODO 6 (do this last): Create a way for a user_id to have multiple conversation threads
    # Requirements:
    #   - If user already exists, then have the user select which thread (conversation_id) they want to use
    #       - Give the option to use a new thread
    #   - Proceed to run_chat() with the correct conversation_id
    #   Hint: This is not a "clean" addition, you may need to restructure how data is stored and indexed
    #         There are many ways to do this. Devise a plan and implement your own solution.
    if user_id in db_manager.conversations_index.keys():
        print('Existing conversation(s) found:')
        existing_conversations = [key for key in db_manager.conversations_index[user_id].keys()]
        for i in range(len(existing_conversations)):
            print(f"{i + 1}. {existing_conversations[i]}")
        user_choice = input("Select a conversation by number or type 'new' to start a new one: ")
        
        is_chosing = True
        while is_chosing:
            try:
                match user_choice:
                    case 'new':
                        chat_id = len(existing_conversations) + 1
                        is_chosing = False
                        break
                    case _:
                        choice_num = int(user_choice)
                        if choice_num < 1 or choice_num > len(existing_conversations):
                            raise IndexError
                        else:
                            chat_id = choice_num
                            is_chosing = False
                            break
            except (ValueError, IndexError):
                print(f"Sorry {user_choice} is not a valid option.")
                for i in range(len(existing_conversations)):
                    print(f"{i + 1}. {existing_conversations[i]}")
                user_choice = input("Select a conversation by number or type 'new' to start a new one: ")
    conversation_id = f"{user_id}_conversation_{chat_id}"
    run_chat(db_manager, conversation_id, user_id)

    

def run_chat(db_manager: FlatFileManager, conversation_id: str, user_id: str) -> None:
    # --- TODO 2: Check if conversation already exists, printout conversation if so ---
    #   - Add a timer that times how long it took to use get_conversation and print the results after
    start_time = time.perf_counter()
    messages = db_manager.get_conversation(conversation_id, user_id)
    end_time = time.perf_counter()
    duration = end_time - start_time
    if messages:
        for message in messages:
            print(message)
        print(f"Load time: {duration:.4f} seconds")

    print(f"Conversation: '{conversation_id}'. Type 'exit' to quit.")

    while True:
        user_input = input("> ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        # --- TODO 3: Start the performance timer ---
        # Record the start time before performing the database operations.
        # Use time.perf_counter() for high precision.
        start_time = time.perf_counter()

        # --- TODO 4: Implement the Read-Append-Write Cycle ---
        # 1. Get the entire conversation history from the file.
        if not messages:
            messages = []

        # 2. Append the new user message to the list of messages using messages.append()
        #    Each message should be a dictionary, e.g., {"role": "user", "content": user_input}
        messages.append({"role": "user", "content": f"{user_input}"})

        # 3. Create a mock AI response and append it to the list.
        #    The AI response should also be a dictionary using format: {"role": "assistant", "content": ai_response}
        ai_response = "This is a mock response from the AI."
        messages.append({"role": "assistant", "content": f"{ai_response}"})

        # 4. Save the *entire*, updated list of messages back to the file.
        #    Call your db_manager's save method.
        relative_filepath = f"{conversation_id}.json"
        db_manager.save_conversation(conversation_id, user_id, relative_filepath, messages)
        # ----------------------------------------------------

        # --- TODO 5: Stop the timer and calculate duration ---
        # Record the end time and calculate the difference to see how long the
        # entire read-append-write cycle took.
        end_time = time.perf_counter()
        duration = end_time - start_time
        # ---------------------------------------------------

        print(f"AI: {ai_response}")
        print(f"(Operation took {duration:.4f} seconds)")


if __name__ == "__main__":
    main()