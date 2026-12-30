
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
        <p className="eyebrow">Here's What to Know About me</p>

        <h1>Where Technology meets Animal Welfare.</h1>

        <p className="about-lead">
          I enjoy learning about new things in my free time and 
          I want to do everything I can
          to connect one thing to another. </p>

        <p>
          My interests contain a mix of everything you can think of, but I try
          to mention technology, animals, nature, and the environment. I enjoy discovering
          how things work and finding new ways to expand my knowledge. My favorite movie all of
          time is WALL.E, so you can put these together.
        </p>

        <p>
          I'm currently pursuing an artificial intelligence software
          engineering degree, while continuing to explore my interests
          in ecology, conservation, and the natural world.
        </p>

        <p>
          This portfolio is to main teach myself the basics of coding and how the tech world works, before I go all in all projects.
          Here is a little about what you will find in here: what I'm learning, what inspires me, and the goals
          I'm working toward.
        </p>
      </div>

      <div className="about-aspiration">
        <p className="eyebrow">Looking toward the future</p>

        <h2>A future rooted in compassion.</h2>

        <p>
        One of my biggest dreams is to establish an animal and wildlife sanctuary where animals in need can find safety, care, and a permanent home. I want these animals to live out their lives in an
        environment where their individual needs are understood and their happiness and well-being come first. I also hope to establish a separate research facility dedicated to animal health, welfare, and technology.
        My goal is to explore how artificial intelligence, software engineering, and scientific research can help us better understand animals, recognize health concerns earlier, and improve their everyday lives. This research would be entirely cruelty-free.
        I do not believe animals should have to suffer for the sake of scientific progress. The purpose is to develop technology that protects them, improves their care, and gives them the opportunity to live the happiest and healthiest lives possible.
        I want to give animals the care, understanding, and protection they cannot ask us for themselves.
        </p>

        <p>
          I believe animals deserve the opportunity to live happy, healthy, and fulfilling lives. They are an important part of our planet, our ecosystems, and the natural world that sustains us.
          They give so much to the world we share, yet humans have caused tremendous harm to the creatures and environments that depend on it. We have destroyed habitats,
          polluted ecosystems, and put countless species at risk. I find it difficult to accept that the animals who share this planet with us have to suffer because of the choices we make. I want to be part of changing that.
          Animals cannot always communicate their needs or ask us for help, so I want to learn how to understand them better. Through science, research, and technology, I hope to discover ways to recognize their needs,
          prevent suffering, improve their health, and give them the happiest lives possible. I don't want animals to simply survive; I want them to truly live.
        </p>
      </div>
    </section>
  )
}

export default About
