
import os
import pandas as pd

from app.evaluation.dataset import test_dataset

from app.evaluation.metrics import (
    calculate_average
)

from app.evaluation.evaluator import (
    evaluate_answer,
    evaluate_retrieval
)

from app.vector_store import retrieve_documents

from app.rag_pipeline import generate_answer


def evaluate_rag(k=5):

    results = []

    total_tests = len(test_dataset)

    for index, test in enumerate(
        test_dataset,
        start=1
    ):

        question = test["question"]

        expected_answer = test["expected_answer"]

        expected_sources = test["expected_sources"]

        print("\n" + "=" * 60)

        print(f"Test: {index}/{total_tests}")

        print(f"Question: {question}")

        try:

            # STEP 1: Retrieve documents

            documents = retrieve_documents(
                question,
                k=k
            )

            if not documents:

                print("No documents retrieved.")

                raise ValueError(
                    "Empty retrieval result"
                )

            # STEP 2: Extract source metadata

            retrieved_sources = []

            for document in documents:

                source = document.metadata.get(
                    "source",
                    "unknown"
                )

                source = os.path.basename(
                    str(source)
                )

                retrieved_sources.append(source)

            # STEP 3: Prepare context

            context = "\n\n".join(
                document.page_content
                for document in documents
            )

            # STEP 4: Evaluate retrieval

            retrieval_scores = evaluate_retrieval(
                retrieved_sources,
                expected_sources
            )

            # STEP 5: Generate answer

            generated_answer = generate_answer(
                question,
                documents
            )

            # STEP 6: Evaluate answer quality

            answer_scores = evaluate_answer(
                question=question,
                context=context,
                generated_answer=generated_answer,
                expected_answer=expected_answer
            )

            # STEP 7: Store results

            result = {

                "question": question,

                "expected_answer": expected_answer,

                "generated_answer": generated_answer,

                "expected_sources": ", ".join(
                    expected_sources
                ),

                "retrieved_sources": ", ".join(
                    retrieved_sources
                ),

                "precision": retrieval_scores[
                    "precision"
                ],

                "recall": retrieval_scores[
                    "recall"
                ],

                "mrr": retrieval_scores[
                    "mrr"
                ],

                "groundedness": answer_scores[
                    "groundedness"
                ],

                "relevance": answer_scores[
                    "relevance"
                ],

                "hallucination": answer_scores[
                    "hallucination"
                ],

                "reason": answer_scores["reason"]

            }

            results.append(result)

            # STEP 8: Display results

            print("\nGenerated Answer:")
            print(generated_answer)

            print("\nRetrieval Scores:")

            print(
                f"Precision: {retrieval_scores['precision']:.2f}"
            )

            print(
                f"Recall: {retrieval_scores['recall']:.2f}"
            )

            print(
                f"MRR: {retrieval_scores['mrr']:.2f}"
            )

            print("\nAnswer Scores:")

            print(
                f"Groundedness: {answer_scores['groundedness']:.2f}"
            )

            print(
                f"Relevance: {answer_scores['relevance']:.2f}"
            )

            print(
                f"Hallucination: {answer_scores['hallucination']:.2f}"
            )

        except Exception as error:

            print(f"Evaluation failed: {error}")

            # Continue evaluating remaining questions

            continue

    return results


def save_results(results):

    if not results:

        print("No evaluation results available.")

        return

    os.makedirs(
        "evaluation_results",
        exist_ok=True
    )

    # Save individual evaluation results

    dataframe = pd.DataFrame(results)

    dataframe.to_csv(
        "evaluation_results/rag_evaluation.csv",
        index=False
    )

    print("\nDetailed report saved!")


    # Calculate average metrics

    summary = calculate_average(results)

    print("\n" + "=" * 50)

    print("OVERALL RAG EVALUATION")

    print("=" * 50)

    for metric, score in summary.items():

        print(f"{metric}: {score}")


    # Save summary report

    summary_dataframe = pd.DataFrame(
        [summary]
    )

    summary_dataframe.to_csv(
        "evaluation_results/summary.csv",
        index=False
    )

    print("\nSummary report saved!")


if __name__ == "__main__":

    print("Starting RAG Evaluation System...")

    results = evaluate_rag(k=5)

    save_results(results)

    print("\nRAG Evaluation Completed!")
