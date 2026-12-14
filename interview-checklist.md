# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1. Module 1: our architecture consits of mchat page and ai agent to response the answers.
Module 3a : we have the we added the mcp prototcol in our apllication which will handle the tolls to be called by own
Module 3b : In 3b we added guardrail so that any employee should not access the other employee claims  if we type other users employee id in prompt the model will not answer that.
Module 6 : we updated the scenarios.yaml added the evals  for continuous integration

2. Module 2: It can be done using citation. citation is the technique in which we provides the thing from which we have retrived the answer(like in case of pdf from which page this ans is referred from). 
3. Module 6 : we created evals for that and then check the answer against the model answer by comparing.

3. Module 3a : the agent is not allowed to take any decision the model is making things simpler for the users. In first call the model provides the client with all tools and in the next model call it takes the output from the tools in json format ad deilivers to the user in the natural language.

  Module 3b : the agent should not used any fabricated data it should use only meta data for anlayzing the prompts 


Module 4 : the agent is not allowed to apporve the claims the only thing agent is permitetd to do is to scan the picture and provide relevant information

Module 5 : The agnet is not allowed to generate hash by its own and also not approve the links. 

4. Module 1: Once the model's api fails , you try to again request the model after time intervals , that is decided using exponential backoff and once u have sent requeest 3 times the further requests are not entertained.

5. Module 1 : the data goes to the model is in the form of  generated from text that model would process and produces a output
Module 3a : the data that goes to the model is the prompt that we send to the agent to and it tells us which tools are available


6. Module 2: The data structure used is dictionary to store vectors and the algorithms used are cosine similarity search to find closest vectors form a given vector
Module 3b : data structure used is graphs
Module 4 : The algorithm uses set . In set we are storing vendor name and expense date for checking the duplicate entires of the claims 
Module 5:the system use the datastruture as tuple to return the token.The hmac sha-256 algorithm is used in 5th module.

7. Module 1: the answer cost is determined using tokens , higher the usage of tokens higher the cost. here in my model the answer cost is 91 tokens and time is 1.2s
Module 2: In module 2 , the cost is calling the gemini-embeddings-02 model for making the embeddings.
MOdule 3a& 3b :  In module 3b we need max of 4 ai calls . Two ai calls for the get my status of expense and and anything which we have to search from handbook that also needs an LLM call(RAG). 
Module 4:The cost of the answers depends on the clarity of image . The more unclear the image is the more tokens gemini will spend for finding the vendor name , expense date .

8. Module 1 : For now we have implemented module 1 (calling gemini api), the ui has chatbot that calls gemini api on aksing questions and gives response.we have also run unit testcases to check whether all things works perfect
Module 2 : we have build rag in module two . we have provided the rules and based on that embeddings are created and  store in database and when query is given to llm it is converted to embeddings and using cosine search similarity the reponse is given
Module 3a : we made tool get_expense to and connected it through mcp servers. we made docstring for agent to understand what to do .
Module 3b: we implemented the agent loop using langgraph it will call the model for getting appropriate tools and convert the answer give by tool in giving the ans in natural lanaguage. Also we made the check if any employee tries to find the claims of others, the regex expression will detect the employee id inside the prompt and id of u , provided using meta data.
Module 4:  we implemented three rules fin-001 for checking the expiry(the claim should be file within 30 days after the expense) .  rule fin-003 for checking the limit of meal. rule fin-008 for checking if we are approving the duplicate claims. If all the 3 rules passed the claim is approved and if we find something above the rule limits, the claim goes for approval from manager.
Module 5 : we implemented the managers approval for manager reviews .we first made the hash using 3 parameters claim_id, status, expiry date and then we make the token by adding hash value in this parameters then we checked the token whether it is valid or not and then we implemented the record function for storing this in the claim.db.  

