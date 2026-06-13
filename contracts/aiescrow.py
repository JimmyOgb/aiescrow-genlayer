from genlayer import Contract, web_fetch, llm_call, state

class AIEscrow(Contract):
    def __init__(self):
        self.jobs = state([])  # list of job dicts
        self.job_counter = state(0)

    @Contract.public
    def create_job(self, freelancer: str, requirements: str, deposit: int):
        job_id = self.job_counter.get()
        job = {
            "id": job_id,
            "client": self.msg.sender,
            "freelancer": freelancer,
            "requirements": requirements,
            "deposit": deposit,
            "status": "open",
            "submission": None,
            "verified": False
        }
        jobs = self.jobs.get()
        jobs.append(job)
        self.jobs.set(jobs)
        self.job_counter.set(job_id + 1)
        return job_id

    @Contract.public
    def accept_job(self, job_id: int):
        jobs = self.jobs.get()
        for job in jobs:
            if job["id"] == job_id and job["freelancer"] == self.msg.sender:
                job["status"] = "in_progress"
                self.jobs.set(jobs)
                return True
        return False

    @Contract.public
    def submit_work(self, job_id: int, submission_url: str):
        jobs = self.jobs.get()
        for job in jobs:
            if job["id"] == job_id and job["freelancer"] == self.msg.sender:
                job["submission"] = submission_url
                job["status"] = "submitted"
                self.jobs.set(jobs)
                return True
        return False

    @Contract.public
    def verify_submission(self, job_id: int):
        # AI Verification using GenLayer
        jobs = self.jobs.get()
        for job in jobs:
            if job["id"] == job_id:
                # Fetch submission if needed
                if job.get("submission"):
                    content = web_fetch(job["submission"])  # or GitHub etc.
                    prompt = f"Does this work meet the requirements: {job['requirements']}?\nSubmission: {content[:2000]}"
                    verification = llm_call(prompt, model="gpt-4o")
                    job["verified"] = "yes" in verification.lower()
                    if job["verified"]:
                        job["status"] = "completed"
                    else:
                        job["status"] = "disputed"
                    self.jobs.set(jobs)
                    return job["verified"]
        return False

    @Contract.public
    def release_payment(self, job_id: int):
        # Logic for releasing funds (simplified)
        pass

    @Contract.view
    def get_job(self, job_id: int):
        jobs = self.jobs.get()
        for job in jobs:
            if job["id"] == job_id:
                return job
        return None
