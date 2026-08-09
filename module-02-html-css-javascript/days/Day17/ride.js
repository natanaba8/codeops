// PART 1: Function Basics
// TODO: Write sumDistances
const sumDistances = (...distances) => {
  return distances.reduce((total, d) => total + d, 0);
};

// TODO: Write calculateBaseFare
const calculateBaseFare = (totalDistance, ratePerKm = 15) => {
  return totalDistance * ratePerKm;
};

// TODO: Write formatCurrency
const formatCurrency = (amount) => {
  // make sure it's a float string with 2 decimals
  return amount.toFixed(2) + ' ETB';
};

// PART 2: Higher-Order Functions
// TODO: Write makeSurgeMultiplier
function makeSurgeMultiplier(surgeRate) {
  // return a new function (closure over surgeRate)
  return (baseFare) => {
    return baseFare * surgeRate;
  };
}

// PART 3: Closures
// TODO: Write makeDriverTracker
function makeDriverTracker() {
  let tripsCompleted = 0; // private state

  return {
    recordTrip: () => {
      tripsCompleted = tripsCompleted + 1;
    },
    getTrips: () => {
      return tripsCompleted;
    }
  };
}

// PART 4: Composition & Callbacks
function generateReceipt(distances, surgeFn, tracker, callback) {
  // 1. Record the trip
  tracker.recordTrip();

  // 2. Sum the distances (spread array into rest params)
  const totalDistance = sumDistances(...distances);

  // 3. Calculate base fare (default rate inside calculateBaseFare)
  const baseFare = calculateBaseFare(totalDistance);

  // 4. Apply surge pricing
  const totalFare = surgeFn(baseFare);

  // 5. Format to ETB
  const formattedFare = formatCurrency(totalFare);

  // 6. Create message string using template literals
  const tripNumber = tracker.getTrips();
  const message = `Trip #${tripNumber}: Total Fare is ${formattedFare}.`;

  // 7. Invoke the callback with the message
  callback(message);
}

// TESTING YOUR CODE
// 1. Setup our driver tracker and regular/rush hour pricing
const tayesTracker = makeDriverTracker();
const standardPricing = makeSurgeMultiplier(1.0);
const rushHourPricing = makeSurgeMultiplier(1.5);

// 2. A simple callback function for logging
const printToConsole = (message) => console.log(message);

// 3. Process Ride 1 (Standard pricing)
// A passenger goes 2km, stops, then goes another 3km
generateReceipt([2, 3], standardPricing, tayesTracker, printToConsole);
// Expected Output: "Trip #1: Total Fare is 75.00 ETB."

// 4. Process Ride 2 (Rush Hour pricing)
// A passenger goes 10km
generateReceipt([10], rushHourPricing, tayesTracker, printToConsole);
// Expected Output: "Trip #2: Total Fare is 225.00 ETB."