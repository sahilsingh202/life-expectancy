const form =
    document.getElementById("predictionForm");

const button =
    document.getElementById("predictButton");

const result =
    document.getElementById("result");

const predictionValue =
    document.getElementById("predictionValue");

const errorBox =
    document.getElementById("error");

const placeholder =
    document.getElementById("placeholder");


form.addEventListener("submit", async function (event) {

    event.preventDefault();


    // Hide previous results

    result.classList.add("hidden");

    errorBox.classList.add("hidden");
    
    placeholder.classList.remove("hidden");


    // Loading

    button.disabled = true;

    button.textContent = "Predicting...";


    // Collect input data

    const data = {

        country:
            Number(
                document.getElementById("country").value
            ),

        year:
            Number(
                document.getElementById("year").value
            ),

        status:
            Number(
                document.getElementById("status").value
            ),


        adult_mortality:
            Number(
                document.getElementById(
                    "adult_mortality"
                ).value
            ),

        infant_deaths:
            Number(
                document.getElementById(
                    "infant_deaths"
                ).value
            ),

        under_five_deaths:
            Number(
                document.getElementById(
                    "under_five_deaths"
                ).value
            ),


        alcohol:
            Number(
                document.getElementById(
                    "alcohol"
                ).value
            ),

        percentage_expenditure:
            Number(
                document.getElementById(
                    "percentage_expenditure"
                ).value
            ),

        hepatitis_b:
            Number(
                document.getElementById(
                    "hepatitis_b"
                ).value
            ),

        measles:
            Number(
                document.getElementById(
                    "measles"
                ).value
            ),

        bmi:
            Number(
                document.getElementById(
                    "bmi"
                ).value
            ),

        polio:
            Number(
                document.getElementById(
                    "polio"
                ).value
            ),

        total_expenditure:
            Number(
                document.getElementById(
                    "total_expenditure"
                ).value
            ),

        diphtheria:
            Number(
                document.getElementById(
                    "diphtheria"
                ).value
            ),

        hiv_aids:
            Number(
                document.getElementById(
                    "hiv_aids"
                ).value
            ),

        gdp:
            Number(
                document.getElementById(
                    "gdp"
                ).value
            ),

        population:
            Number(
                document.getElementById(
                    "population"
                ).value
            ),

        thinness_1_19_years:
            Number(
                document.getElementById(
                    "thinness_1_19_years"
                ).value
            ),

        thinness_5_9_years:
            Number(
                document.getElementById(
                    "thinness_5_9_years"
                ).value
            ),

        income_composition_of_resources:
            Number(
                document.getElementById(
                    "income_composition_of_resources"
                ).value
            ),

        schooling:
            Number(
                document.getElementById(
                    "schooling"
                ).value
            )
    };


    try {

        const response =
            await fetch("/predict", {

                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body:
                    JSON.stringify(data)
            });


        const responseData =
            await response.json();


        if (
            responseData.success
        ) {

            predictionValue.textContent =
                responseData
                    .predicted_life_expectancy
                    .toFixed(2);

            result.classList.remove(
                "hidden"
            );

            placeholder.classList.add(
                "hidden"
            );

        } else {

            errorBox.textContent =
                responseData.error ||
                "Prediction failed.";

            errorBox.classList.remove(
                "hidden"
            );

            placeholder.classList.add(
                "hidden"
            );
        }


    } catch (error) {

        errorBox.textContent =
            "Unable to connect to the prediction server.";

        errorBox.classList.remove(
            "hidden"
        );

        placeholder.classList.add(
            "hidden"
        );

        console.error(error);

    } finally {

        button.disabled = false;

        button.textContent =
            "Predict Life Expectancy";
    }

});