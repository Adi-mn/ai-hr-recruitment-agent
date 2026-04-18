#!/usr/bin/env python3
"""
Script to populate the HR system with sample candidates and jobs
"""
import asyncio
import httpx


async def add_sample_data():
    """Add sample candidates and jobs to the system."""

    base_url = "http://127.0.0.1:8001/api"

    # Sample candidates
    candidates = [
        {
            "first_name": "John",
            "last_name": "Smith",
            "email": "john.smith@email.com",
            "skills": ["python", "machine learning", "data science", "tensorflow"],
            "experience_years": 5
        },
        {
            "first_name": "Sarah",
            "last_name": "Wilson",
            "email": "sarah.wilson@email.com",
            "skills": ["javascript", "react", "node.js", "mongodb", "aws"],
            "experience_years": 4
        },
        {
            "first_name": "Mike",
            "last_name": "Brown",
            "email": "mike.brown@email.com",
            "skills": ["java", "spring boot", "microservices", "docker"],
            "experience_years": 6
        },
        {
            "first_name": "Lisa",
            "last_name": "Garcia",
            "email": "lisa.garcia@email.com",
            "skills": ["c#", ".net", "sql server", "azure", "kubernetes"],
            "experience_years": 7
        },
        {
            "first_name": "Tom",
            "last_name": "Anderson",
            "email": "tom.anderson@email.com",
            "skills": ["go", "kubernetes", "docker", "aws", "terraform"],
            "experience_years": 8
        }
    ]

    # Sample jobs
    jobs = [
        {
            "title": "Senior Data Scientist",
            "department": "Data Science",
            "description": "Lead data science initiatives using Python, ML, and advanced analytics. Work with large datasets and build predictive models.",
            "required_skills": ["python", "machine learning", "data science", "tensorflow"],
            "min_experience_years": 4
        },
        {
            "title": "Frontend Developer",
            "department": "Engineering",
            "description": "Build modern web applications using React, JavaScript, and Node.js. Experience with cloud platforms preferred.",
            "required_skills": ["javascript", "react", "node.js", "aws"],
            "min_experience_years": 3
        },
        {
            "title": "Backend Java Developer",
            "department": "Engineering",
            "description": "Develop scalable backend services using Java, Spring Boot, and microservices architecture.",
            "required_skills": ["java", "spring boot", "microservices", "docker"],
            "min_experience_years": 5
        },
        {
            "title": "Cloud Engineer",
            "department": "Infrastructure",
            "description": "Design and maintain cloud infrastructure using Kubernetes, Docker, and infrastructure as code.",
            "required_skills": ["kubernetes", "docker", "aws", "terraform"],
            "min_experience_years": 4
        },
        {
            "title": "Full Stack .NET Developer",
            "department": "Engineering",
            "description": "Develop enterprise applications using C#, .NET, SQL Server, and Azure cloud services.",
            "required_skills": ["c#", ".net", "sql server", "azure"],
            "min_experience_years": 5
        }
    ]

    async with httpx.AsyncClient() as client:
        print("🚀 Adding sample candidates...")

        for candidate in candidates:
            try:
                response = await client.post(f"{base_url}/candidates/", json=candidate)
                if response.status_code == 201:
                    print(f"✅ Added candidate: {candidate['first_name']} {candidate['last_name']}")
                else:
                    print(f"❌ Failed to add {candidate['first_name']}: {response.text}")
            except Exception as e:
                print(f"❌ Error adding {candidate['first_name']}: {str(e)}")

        print("\n🚀 Adding sample jobs...")

        for job in jobs:
            try:
                response = await client.post(f"{base_url}/jobs/", json=job)
                if response.status_code == 201:
                    print(f"✅ Added job: {job['title']}")
                else:
                    print(f"❌ Failed to add job {job['title']}: {response.text}")
            except Exception as e:
                print(f"❌ Error adding job {job['title']}: {str(e)}")

        print("\n📊 Fetching current data...")

        # Get all candidates
        try:
            response = await client.get(f"{base_url}/candidates/")
            if response.status_code == 200:
                candidates_data = response.json()
                print(f"📈 Total candidates: {len(candidates_data)}")
            else:
                print(f"❌ Failed to fetch candidates: {response.text}")
        except Exception as e:
            print(f"❌ Error fetching candidates: {str(e)}")

        # Get all jobs
        try:
            response = await client.get(f"{base_url}/jobs/")
            if response.status_code == 200:
                jobs_data = response.json()
                print(f"📈 Total jobs: {len(jobs_data)}")
            else:
                print(f"❌ Failed to fetch jobs: {response.text}")
        except Exception as e:
            print(f"❌ Error fetching jobs: {str(e)}")

        print("\n🎉 Sample data population complete!")


if __name__ == "__main__":
    asyncio.run(add_sample_data())