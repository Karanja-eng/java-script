export default function List() {
  const Fruits = [
    { name: "apple", CALORIES: 96 },
    { name: "banana", CALORIES: 98 },
    { name: "melon", CALORIES: 95 },
    { name: "mangoe", CALORIES: 92 },
  ];
  //Fruits.sort((a, b) => a.name.localeCompare(b.name));
  //Fruits.sort((a, b) => a.CALORIES - b.CALORIES);

  //   const listItems = Fruits.map((fruit) => (
  //     <li key={fruit.name}>
  //       <strong>{fruit.name}</strong>: {fruit.CALORIES}
  //     </li>
  //   ));

//   const lowCalories = Fruits.filter((fruit) => fruit.CALORIES > 95);
//   const listItems = lowCalories.map((lowCalories) => (
//     <li key={lowCalories.name}>
//       <strong>{lowCalories.name}</strong>: {lowCalories.CALORIES}
//     </li>
//   ));

  return (<List items={Fruits} category);
}
