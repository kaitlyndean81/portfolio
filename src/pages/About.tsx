import botanicalSprig from '../assets/botanical-sprig.svg'
function About() {
  return (
    <section className="about-page">
      <img
  src={botanicalSprig}
  alt=""
  className="about-botanical"
  aria-hidden="true"
/>
      <div className="about-intro">
        <p className="eyebrow">A little about me</p>

        <h1>Curious by nature, always growing.</h1>

        <p className="about-lead">
          I'm someone who enjoys learning, exploring new ideas,
          and finding connections between the things that
          make our world interesting.
        </p>

        <p>
          My interests bring together technology, creativity,
          animals, nature, and the environment. I enjoy discovering
          how things work and finding new ways to expand my knowledge.
        </p>

        <p>
          This portfolio is a reflection of that journey:
          what I'm learning, what inspires me, and the goals
          I'm working toward.
        </p>
      </div>

      <div className="about-aspiration">
        <p className="eyebrow">Looking toward the future</p>

        <h2>A future rooted in compassion.</h2>

        <p>
          One of my long-term dreams is to establish an animal
          and wildlife sanctuary where animals in need can find
          safety, care, and a second chance.
        </p>
      </div>
    </section>
  )
}

export default About
