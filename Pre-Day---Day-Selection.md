# **Inputs and Data sources**

* Attribute: shipment_frequency
* Table: contract
* Schema: freight
* Database: simmobility
* Procedure: get_freight_annual_contract_size

# **Methodology**

This model iterates over all previously calculated shipment frequencies. The probability that a shipment can take place on a given day is defined by the following equation, assuming 261 working days per year.

P_sij = F_tij/261 

Then, the model uses this probability to compare against a random draw, with the binary output of 0 “Shipment not simulated” or 1 “Shipment to be simulated”.

Note that some models still don't produce fully coherent outputs. In this case, some predictions of earlier models might lead to shipments for which P_sij > 1. In these situations, P_sij is floored and 'replicated' P_sij times.

# **Outputs**

Shipments to be simulated on a given day.

**User Debug mode specifications (NOT YET IMPLEMENTED)**
* Message 1: Report on any shipments that need further processing: “x out of y shipments have frequencies bigger than 261, these shipments were transformed into w records. A total of z records is to be processed.”
* Message 2: Report on output: “x out of y records were selected to be simulated.”

**The data is output and stored in the following table:**
* Table: shipments
* Schema: demand
* Database: simmobility


# **More info**

Check DaySelection.cpp and DaySelection.hpp