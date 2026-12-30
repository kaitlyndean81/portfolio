
type Credential = {
  title: string
  provider: string
  date?: string
  type?: string
}

type Category = {
  name: string
  credentials: Credential[]
}

const categories: Category[] = [
  {
    name: 'Artificial Intelligence & Software Engineering',
    credentials: [
      {
        title: 'Web Development for Beginners',
        provider: 'Cursa',
        type: 'Course Certificate',
      },
      {
        title: 'Prompt Engineering Essentials',
        provider: 'FreeAcademy.ai',
        type: 'Course Certificate',
      },
      {
        title: 'Basics of Python',
        provider: 'UniAthena',
        type: 'Course Certificate',
      },
    ],
  },
  {
    name: 'Information Technology & Cybersecurity',
    credentials: [
      {
        title: 'Risk Management Framework for Systems and Organizations: Introductory Course',
        provider: 'National Institute of Standards and Technology (NIST)',
        date: 'August 13, 2026',
        type: 'Course Certificate',
      },
      {
        title: 'Control Baselines for Information Systems and Organizations',
        provider: 'National Institute of Standards and Technology (NIST)',
        date: 'August 13, 2026',
        type: 'Course Certificate',
      },
      {
        title: 'Security and Privacy Controls for Information Systems and Organizations',
        provider: 'National Institute of Standards and Technology (NIST)',
        date: 'August 13, 2026',
        type: 'Course Certificate',
      },
      {
        title: 'Assessing Security and Privacy Controls in Information Systems and Organizations',
        provider: 'National Institute of Standards and Technology (NIST)',
        date: 'August 13, 2026',
        type: 'Course Certificate',
      },
    ],
  },
  {
    name: 'Healthcare & Caregiving',
    credentials: [
      {
        title: 'Caregiving & HHA Training',
        provider: 'Mission Care / MyCNAJobs',
        date: 'January 15, 2026',
      },
      {
        title: 'Caregiving Training',
        provider: 'Perfect Aide',
        date: 'August 15, 2026',
      },
      {
        title: 'Certified Caregiver',
        provider: 'MyCNAJobs',
        date: 'January 10, 2026',
      },
      {
        title: 'COVID-19 Training',
        provider: 'MyCNAJobs.com',
        date: 'January 10, 2026',
      },
      {
        title: 'CPR & First Aid Certification',
        provider: 'Perfect Aide Academy',
        date: 'August 15, 2026',
      },
      {
        title: 'Seizure Recognition and First Aid Certification',
        provider: 'Epilepsy Foundation',
        date: 'May 19, 2026',
      },
      {
        title: 'Dementia Training for Caregivers',
        provider: 'JEA Senior Living',
        date: 'January 15, 2026',
      },
      {
        title: 'Introduction to Home Health Aide',
        provider: 'Mission Care',
        date: 'January 10, 2026',
      },
      {
        title: 'HIPAA Training',
        provider: 'HIPAAtraining.us',
        date: 'April 27, 2026',
      },
    ],
  },
  {
    name: 'Business & Professional Development',
    credentials: [
      {
        title: 'Six Sigma White Belt',
        provider: 'Six Sigma Online',
        date: 'January 11, 2026',
      },
      {
        title: 'Be There Certificate',
        provider: 'Born This Way Foundation',
        date: 'April 13, 2025',
      },
    ],
  },
  {
    name: 'Skilled Trades & Technical Training',
    credentials: [
      {
        title: 'Welding Certificate of Accomplishment',
        provider: 'Path-to-Pro',
        date: 'January 10, 2026',
      },
      {
        title: 'HVAC Certificate of Accomplishment',
        provider: 'Path-to-Pro',
        date: 'January 10, 2026',
      },
    ],
  },
  {
    name: 'Research & Education',
    credentials: [
      {
        title: 'Open Science 101',
        provider: 'NASA',
        date: 'November 1, 2026',
      },
    ],
  },
  {
    name: 'Languages & Communication',
    credentials: [
      {
        title: 'American Sign Language 1',
        provider: 'Oklahoma School for the Deaf',
        date: 'December 14, 2026',
      },
      {
        title: 'American Sign Language 2',
        provider: 'Oklahoma School for the Deaf',
        date: 'December 14, 2026',
      },
    ],
  },
]

function Certifications() {
  return (
    <section className="certifications-page">
      <div className="certifications-intro">
        <p className="eyebrow">Professional Development</p>
        <h1>Certifications & Credentials</h1>
        <p>
         Explore a continuously growing collection of courses, certificates,
         and professional training I've completed throughout my learning journey. 
         These credentials represent the different subjects I've explored,
         the skills I've developed, and my commitment to continuing my education.
        </p>
      </div>

      <div className="certification-categories">
        {categories.map((category) => (
          <details className="certification-category" key={category.name}>
            <summary>{category.name}</summary>

            <div className="category-content">
              {category.credentials.map((credential) => (
                <article className="credential-entry" key={credential.title}>
                  <h3>{credential.title}</h3>
                  <p>{credential.provider}</p>

                  {credential.date && (
                    <p className="credential-date">
                      Completed {credential.date}
                    </p>
                  )}

                  {credential.type && (
                    <p className="credential-type">
                      {credential.type}
                    </p>
                  )}
                </article>
              ))}
            </div>
          </details>
        ))}
      </div>
    </section>
  )
}

export default Certifications
