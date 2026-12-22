// TypeScript runs directly with Node.js (type annotations are stripped at run time).

enum Level {
  Beginner = "beginner",
  Expert = "expert",
}

interface Person {
  name: string;
  languages: string[];
  level: Level;
}

function greet(person: Person): string {
  const list = person.languages.join(", ");
  return `Hi ${person.name}! You write ${list} at ${person.level} level.`;
}

const me: Person = { name: "Cove user", languages: ["TypeScript", "Python"], level: Level.Beginner };
console.log(greet(me));
