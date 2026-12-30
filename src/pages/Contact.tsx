
function Contact() {
  return (
    <section className="contact-page">
      <p className="eyebrow">Get in Touch</p>

      <h1>Let's Connect</h1>

      <p>
        Whether you'd like to discuss technology, research, nature,
        or simply share an interesting idea, I'd be happy to hear
        from you. I'm always open to connecting with others
        who enjoy learning, exploring new ideas, and sharing knowledge.
      </p>

      <div className="contact-details">
        <h2>Email</h2>
        <a href="mailto:kaitlyndean@proton.me">
          kaitlyndean@proton.me
        </a>
      </div>

      <div className="contact-profiles">
        <h2>Find Me Online</h2>

        <div className="profile-links">
          <a
            href="https://github.com/kaitlyndean81"
            target="_blank"
            rel="noopener noreferrer"
          >
            GitHub
          </a>

          <a
            href="https://www.linkedin.com/in/kaitlyn-dean-930668456/"
            target="_blank"
            rel="noopener noreferrer"
          >
            LinkedIn
          </a>
        </div>
      </div>
    </section>
  )
}

export default Contact