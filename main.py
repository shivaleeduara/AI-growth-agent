from agents.lead_agent import get_companies
from agents.research_agent import research_company
from agents.scoring_agent import score_company
from agents.personalization_agent import generate_email
from agents.crm_agent import save_company
from agents.email_agent import send_email

companies = get_companies()

print(f"\nFound {len(companies)} companies.\n")

for i, company in enumerate(companies, start=1):

    print("=" * 60)
    print(f"Processing {i}/{len(companies)}: {company}")
    print("=" * 60)

    try:

        print("Researching...")
        company_info = research_company(company)

        print("Scoring...")
        score = int(score_company(company_info))
        print(f"Score: {score}")

        if score < 80:
            print("Skipped (score below threshold).\n")
            continue

        print("Generating email...")
        email = generate_email(company_info)

        print("Saving to CRM...")
        save_company(company_info, score, email)

        # Uncomment when sending real emails
        # send_email(
        #     to="someone@example.com",
        #     subject=f"Partnership Opportunity with {company}",
        #     body=email
        # )

        print("Completed successfully.\n")

        with open("logs/pipeline.log", "a", encoding="utf-8") as log:
            log.write(f"{company} | Score: {score} | SUCCESS\n")

    except Exception as e:

        print(f"Failed: {company}")
        print(e)

        with open("logs/pipeline.log", "a", encoding="utf-8") as log:
            log.write(f"{company} | FAILED | {e}\n")

print("\nPipeline Finished.")