import '../styles/overview.css'

import {
  FileText,
  Clock,
  CheckCircle2,
  Archive,
} from 'lucide-react'

const overviewCards = [
  {
    title: 'Total Articles',
    value: '0',
    description: 'All your writing',
    icon: FileText,
  },
  {
    title: 'Drafts',
    value: '0',
    description: 'Work in progress',
    icon: Clock,
  },
  {
    title: 'Published',
    value: '0',
    description: 'Available on your portfolio',
    icon: CheckCircle2,
  },
  {
    title: 'Archived',
    value: '0',
    description: 'Stored for later reference',
    icon: Archive,
  },
]

function Overview() {
  return (
    <section className="dashboard-overview">
      <div className="dashboard-page-heading">
        <span className="eyebrow">Your workspace</span>
        <h1>Good evening.</h1>
        <p>
          Welcome to your writing studio. Here's an overview of your
          publishing workspace.
        </p>
      </div>

      <div className="overview-stats">
        {overviewCards.map((card) => {
          const Icon = card.icon

          return (
            <article className="overview-stat-card" key={card.title}>
              <div className="overview-stat-icon">
                <Icon size={21} strokeWidth={1.7} />
              </div>

              <div>
                <p className="overview-stat-title">{card.title}</p>
                <h2>{card.value}</h2>
                <p className="overview-stat-description">
                  {card.description}
                </p>
              </div>
            </article>
          )
        })}
      </div>

      <section className="overview-section">
        <div className="overview-section-heading">
          <div>
            <h2>Recent writing</h2>
            <p>Your latest articles and drafts will appear here.</p>
          </div>
        </div>

        <div className="overview-empty-state">
          <FileText size={32} strokeWidth={1.4} />
          <h3>Your writing space is ready.</h3>
          <p>
            Once you create your first article, it will appear here.
          </p>
        </div>
      </section>
    </section>
  )
}

export default Overview