import botanicalSprig from '../assets/botanical-sprig.svg'
import birdSprig from '../assets/bird-sprig.svg'
function Home() {
  return (
    <section className="home-page">
      <img
  src={botanicalSprig}
  alt=""
  className="home-botanical"
  aria-hidden="true"
/>
<img src={birdSprig} alt="" className="home-bird" aria-hidden="true" />
      <div className="home-intro">
        <p className="eyebrow">A little about me</p>

        <h1>
          A little space for
          <span> everything I am.</span>
        </h1>

        <p className="home-introduction">
          I'm a curious, creative, and continually learning individual
          with interests spanning technology, nature, animals,
          and the world around me.
        </p>

        <p className="home-description">
          This is a space to share what I'm learning, the things
          that inspire me, and the ideas I'm exploring along the way.
        </p>
      </div>

      <div className="home-decoration">
        <p>Curiosity · Creativity · Growth</p>
      </div>
      <img
  src={botanicalSprig}
  alt=""
  className="home-botanical-secondary"
  aria-hidden="true"
/>
    </section>
  )
}

export default Home
