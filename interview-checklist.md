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

2.Module 2: It can be done using citation. citation is the technique in which we provides the thing from which we have retrived the answer(like in case of pdf from which page this ans is referred from). 

3.Module 3a : the agent is not allowed to take any decision the model is making things simpler for the users. In first call the model provides the client with all tools and in the next model call it takes the output from the tools in json format ad deilivers to the user in the natural language.
Module 3b : the agent should not used any fabricated data it should use only meta data for anlayzing the prompts 

4. Module 1: Once the model's api fails , you try to again request the model after time intervals , that is decided using exponential backoff and once u have sent requeest 3 times the further requests are not entertained.

5.Module 1 : the data goes to the model is in the form of  generated from text that model would process and produces a output
Module 3a : the data that goes to the model is the prompt that we send to the agent to and it tells us which tools are available

6.Module 2: The data structure used is dictionary to store vectors and the algorithms used are cosine similarity search to find closest vectors form a given vector
Module 3b : data structure used is graphs

7.Module 1: the answer cost is determined using tokens , higher the usage of tokens higher the cost. here in my model the answer cost is 91 tokens and time is 1.2s

8.Module 1 : For now we have implemented module 1 (calling gemini api), the ui has chatbot that calls gemini api on aksing questions and gives response.we have also run unit testcases to check whether all things works perfect
Module 2 : we have build rag in module two . we have provided the rules and based on that embeddings are created and  store in database and when query is given to llm it is converted to embeddings and using cosine search similarity the reponse is given
