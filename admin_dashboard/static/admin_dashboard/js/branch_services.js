// State to track selected service IDs
let selectedRemoveServiceIds = new Set();
let selectedAddServiceIds = new Set();

/**
 * Loads branch services for display in the table.
 *
 * This function fetches branch services from the server and displays them in the table.
 * It shows a loading spinner while fetching data and handles both success and error responses.
 *
 * @param {string} [search=""] - The search query to filter branch services.
 */
function loadBranchServicesForDisplay(search = "") {
  var table = $("#BranchServicesTableBody");
  const url = $("#branchContainer").data("branch-services-url");
  // const counterElement = $("#branchOverviewTotalServicesCounter");

  table.empty();
  table.append(
    `<tr>
        <td colspan="7" class="text-center py-3">
            <div class="spinner-border text-primary " role="status">
                <span class="sr-only">Loading...</span>
            </div>
        </td>
    </tr>
        `
  );

  $.ajax({
    url: url,
    type: "GET",
    data: {
      search: search,
    },

    success: function (response) {
      var data = response.services;

      table.empty();
      if (data.length == 0) {
        table.append(
          `<tr><td colspan="7" class="text-center">No Services Found</td></tr>`
        );
      } else {
        $.each(data, function (index, service) {
          table.append(
            `<tr>
                  <td>${index + 1}</td>
                  <td>${service.name}</td>
                  <td>${service.duration} minutes</td>
                  <td>$${service.base_price}</td>
                  <td>$${service.branch_price}</td>
                  <td>${
                    service.status
                      ? `<span class="badge bg-success">Active</span>`
                      : `<span class="badge bg-danger">Inactive</span>`
                  }</td>
                  <td>
                    <button 
                      class="btn btn-sm btn-primary" 
                      data-service='${JSON.stringify(service)}'
                      onclick="openServiceModal(this)" >
                          Edit
                      </button>
                    <button class="btn btn-sm btn-danger"  onclick="configureDeleteModal('Branch Service', '${
                      service.id
                    }', '/admin-app/api/branch-service/delete/')">Delete</button>
                  </td>
                </tr>`
          );
        });
      }
    },

    error: function (error) {
      console.log("Error: ", error);
      table.empty();
      table.append(
        `<tr>
            <td colspan="7" class="text-center text-danger">Failed to load services. Please try again.</td>
        </tr>
        `
      );
    },
  });
}

/**
 * Loads branch services for removal and populates the table with the results.
 * Displays a loading spinner while fetching data and handles errors gracefully.
 *
 * @param {string} [search=""] - The search query to filter services.
 */
function loadBranchServicesForRemoval(search = "") {
  const table = $("#removeServicesTableBody");
  const url = $("#branchContainer").data("branch-services-url");

  table.empty();
  table.append(
    `<tr>
        <td colspan="5" class="text-center py-3">
            <div class="spinner-border text-primary" role="status">
                <span class="sr-only">Loading...</span>
            </div>
        </td>
      </tr>`
  );

  $.ajax({
    url: url,
    type: "GET",
    data: { search: search },

    success: function (response) {
      const data = response.services;

      table.empty();
      if (data.length === 0) {
        table.append(
          `<tr><td colspan="5" class="text-center">No Services Found</td></tr>`
        );
      } else {
        $.each(data, function (index, service) {
          const isChecked = selectedRemoveServiceIds.has(service.id)
            ? "checked"
            : "";

          table.append(
            `<tr>
                  <td>
                    <input 
                      type="checkbox" 
                      class="select-remove-service" 
                      data-id="${service.id}" 
                      ${isChecked} 
                    />
                  </td>
                  <td>${service.name}</td>
                  <td>${service.duration} minutes</td>
                  <td>$${service.base_price}</td>
                  <td>$${service.branch_price}</td>
                </tr>`
          );
        });

        // Update state when checkboxes are clicked
        $(".select-remove-service").on("change", function () {
          const serviceId = $(this).data("id");
          if ($(this).is(":checked")) {
            selectedRemoveServiceIds.add(serviceId);
          } else {
            selectedRemoveServiceIds.delete(serviceId);
          }
        });
      }
    },

    error: function (error) {
      console.log("Error: ", error);
      table.empty();
      table.append(
        `<tr>
            <td colspan="5" class="text-center text-danger">Failed to load services. Please try again.</td>
        </tr>`
      );
    },
  });
}

/**
 * Loads unassociated(branch not have) services for addition to a branch.
 *
 * This function fetches unassociated services from the server and populates
 * the table with the fetched data. It also handles the display of a loading
 * spinner while the data is being fetched and updates the table based on the
 * response.
 *
 * @param {string} [search=""] - The search query to filter services.
 */
function loadUnassociatedServicesForAddition(search = "") {
  const url = $("#branchContainer").data("unassociated-services-url");
  const table = $("#addServicesTableBody");
  table.empty();

  // Show loading spinner
  table.append(`
    <tr>
      <td colspan="5" class="text-center py-3">
        <div class="spinner-border text-primary" role="status">
          <span class="sr-only">Loading...</span>
        </div>
      </td>
    </tr>
  `);

  $.ajax({
    url: url,
    type: "GET",
    data: { search: search },

    success: function (response) {
      const data = response.services;

      table.empty();
      if (data.length === 0) {
        table.append(`
          <tr>
            <td colspan="5" class="text-center">No Services Found</td>
          </tr>
        `);
      } else {
        $.each(data, function (index, service) {
          const isChecked = selectedAddServiceIds.has(service.id)
            ? "checked"
            : "";

          table.append(`
            <tr>
              <td>
                <input 
                  type="checkbox" 
                  class="select-add-service" 
                  data-id="${service.id}" 
                  ${isChecked} 
                />
              </td>
              <td>${service.name}</td>
              <td>${service.duration} minutes</td>
              <td>$${service.base_price}</td>
              <td>
                <input 
                  type="number" 
                  class="form-control" 
                  placeholder="Leave empty to use $${service.base_price}" 
                  data-id="${service.id}" 
                />
              </td>
            </tr>
          `);
        });

        // Update state when checkboxes are clicked
        $(".select-add-service").on("change", function () {
          const serviceId = $(this).data("id");
          if ($(this).is(":checked")) {
            selectedAddServiceIds.add(serviceId);
          } else {
            selectedAddServiceIds.delete(serviceId);
          }
        });
      }
    },

    error: function () {
      table.empty();
      table.append(`
        <tr>
          <td colspan="5" class="text-center text-danger">Failed to load services. Please try again.</td>
        </tr>
      `);
    },
  });
}

/**
 * Handles the selection and saving of services for a branch.
 *
 * This function binds a click event to the "Add Selected Services" button,
 * which, when clicked, collects the selected services, validates the input,
 * and sends an AJAX POST request to save the selected services for a branch.
 *
 * The function performs the following steps:
 * 1. Disables the save button and shows a loading spinner.
 * 2. Ensures the branch ID is available.
 * 3. Collects the selected services and their branch prices.
 * 4. Validates that at least one service is selected.
 * 5. Sends an AJAX POST request to save the selected services.
 * 6. Handles the success and error responses from the server.
 *
 * The function also refreshes the services tables and resets the selected service IDs.
 */
function handleServiceSelectionAndSave() {
  function saveSelectedServices() {
    const selectedServices = [];
    const branchId = $("#branchContainer").data("branch-id");
    let saveBtn = $("#addSelectedServices");

    saveBtn
      .prop("disabled", true)
      .html(
        `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Saving...`
      );

    // Ensure branch ID is available
    if (!branchId) {
      alert("Branch ID is missing. Please reload the page.");
      saveBtn.prop("disabled", false).html("Add Selected Services");
      return;
    }

    // Loop through selected checkboxes
    $(".select-add-service:checked").each(function () {
      const row = $(this).closest("tr"); // Get the row of the selected checkbox
      const serviceId = $(this).data("id"); // Service ID
      const branchPrice = row.find("input[type='number']").val(); // Branch price

      selectedServices.push({
        id: serviceId,
        branch_price: branchPrice || null, // null if no price is provided
      });
    });

    // Validation: Ensure at least one service is selected
    if (selectedServices.length === 0) {
      alert("Please select at least one service to add.");
      saveBtn.prop("disabled", false).html("Add Selected Services");
      return;
    }

    // Convert selected services into form-encoded string
    const data = {
      branch_id: branchId,
      services: JSON.stringify(selectedServices), // Convert array to string
    };

    // AJAX POST request to save selected services
    $.ajax({
      url: "/admin-app/api/branch-services/add/",
      type: "POST",

      data: data,

      success: function (response) {
        saveBtn.prop("disabled", false).html("Add Selected Services");
        // Refresh the services table
        loadBranchServicesForDisplay(); // Refresh the branch services table
        loadUnassociatedServicesForAddition(); // Refresh the base services table
        loadBranchServicesForRemoval(); // Refresh the removable services table

        // reset selected service IDs
        selectedAddServiceIds = new Set();
        selectedRemoveServiceIds = new Set();
        showNotification(response.message, true);
      },

      error: function (error) {
        console.log("Error: ", error);
        saveBtn.prop("disabled", false).html("Add Selected Services");
        const err = error.responseJSON.message || "An unknown error occurred.";
        alert(`Failed to add services: ${err}`);
      },
    });
  }

  // Bind click event to the Add Selected Services button
  $("#addSelectedServices").on("click", saveSelectedServices);
}

/**
 * Handles the removal of selected services and saves the changes.
 *
 * This function binds a click event to the "Remove Selected Services" button,
 * which triggers the removal of services selected by the user. It performs
 * validation checks, sends an AJAX POST request to remove the services, and
 * updates the UI based on the response.
 *
 * @function handleServiceRemovalAndSave
 *
 * @inner
 * @function removeSelectedServices
 *
 * @description
 * - Disables the "Remove Selected Services" button and shows a loading spinner.
 * - Ensures the branch ID is available.
 * - Collects IDs of selected services.
 * - Validates that at least one service is selected.
 * - Sends an AJAX POST request to remove the selected services.
 * - On success, re-enables the button, refreshes the services tables, and shows a notification.
 * - On error, re-enables the button and shows an error message.
 *
 * @param {string} branchId - The ID of the branch.
 * @param {Array<string>} selectedServices - The IDs of the selected services to be removed.
 * @param {Object} data - The data to be sent with the AJAX request.
 * @param {string} data.branch_id - The ID of the branch.
 * @param {string} data.services - The JSON stringified array of selected service IDs.
 *
 * @returns {void}
 */
function handleServiceRemovalAndSave() {
  function removeSelectedServices() {
    const selectedServices = [];
    const branchId = $("#branchContainer").data("branch-id");
    let removeBtn = $("#removeSelectedServices");

    removeBtn
      .prop("disabled", true)
      .html(
        `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Removing...`
      );

    // Ensure branch ID is available
    if (!branchId) {
      alert("Branch ID is missing. Please reload the page.");
      removeBtn.prop("disabled", false).html("Remove Selected Services");
      return;
    }

    // Loop through selected checkboxes
    $(".select-remove-service:checked").each(function () {
      const serviceId = $(this).data("id"); // Service ID
      selectedServices.push(serviceId); // Collect IDs of selected services
    });

    // Validation: Ensure at least one service is selected
    if (selectedServices.length === 0) {
      alert("Please select at least one service to remove.");
      removeBtn.prop("disabled", false).html("Remove Selected Services");
      return;
    }

    // Data to send with the request
    const data = {
      branch_id: branchId,
      services: JSON.stringify(selectedServices), // Convert array to string
    };

    // AJAX POST request to remove selected services
    $.ajax({
      url: "/admin-app/api/branch-services/remove/",
      type: "POST",

      data: data,

      success: function (response) {
        removeBtn.prop("disabled", false).html("Remove Selected Services");
        // $("#manageServicesModal").modal("hide"); // Close the modal
        // Refresh the services table
        loadBranchServicesForDisplay(); // Refresh the branch services table
        loadBranchServicesForRemoval(); // Refresh the removable services table
        loadUnassociatedServicesForAddition(); // Refresh the base services table

        // reset selected service IDs
        selectedAddServiceIds = new Set();
        selectedRemoveServiceIds = new Set();

        showNotification(response.message, true);
      },

      error: function (error) {
        console.log("Error: ", error);
        removeBtn.prop("disabled", false).html("Remove Selected Services");
        const err = error.responseJSON.message || "An unknown error occurred.";
        alert(err);
      },
    });
  }

  // Bind click event to the Remove Selected Services button
  $("#removeSelectedServices").on("click", removeSelectedServices);
}

/**
 * Opens the service modal and populates the form fields with the service data.
 *
 * @param {HTMLElement} button - The button element that was clicked to open the modal.
 * The button should have a data attribute containing the service information.
 */
function openServiceModal(button) {
  // Retrieve the service data from the button's data attribute
  const serviceInfo = $(button).data("service");

  console.log(serviceInfo); // Debugging to verify the data

  // Open the modal
  $("#editServiceModal").modal("show");

  // Populate the form fields
  $("#editServiceId").val(serviceInfo.id);
  $("#editServiceName").text(serviceInfo.name);
  $("#editBasePrice").val(serviceInfo.base_price);
  $("#editBranchPrice").val(serviceInfo.branch_price);

  serviceInfo.status
    ? $("#editServiceStatus").prop("checked", true)
    : $("#editServiceStatus").prop("checked", false);
}

/**
 * Handles the update of a branch service via the edit modal.
 */
function handleBranchServiceUpdate() {
  const form = $("#editServiceForm");
  const saveButton = form.find("button[type='submit']");

  form.on("submit", function (e) {
    e.preventDefault(); // Prevent default form submission

    // Check Bootstrap client-side validation
    if (!this.checkValidity()) {
      form.addClass("was-validated");
      return;
    }

    // Remove validation classes to reset state
    form.removeClass("was-validated");

    const formData = form.serialize(); // Serialize form data for submission
    const url = form.attr("action"); // Get the form's action URL

    // Show loading state on the save button
    saveButton.prop("disabled", true).html(`
      <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Saving...
    `);

    // Perform AJAX request to update the service
    $.ajax({
      url: url,
      type: "POST",
      data: formData,
      success: function (response) {
        // Reset button state
        saveButton.prop("disabled", false).html("Save Changes");

        if (response.success) {
          // Notify success and refresh services table
          showNotification(response.message, true);
          loadBranchServicesForDisplay(); // Refresh branch services list
          $("#editServiceModal").modal("hide"); // Close the modal
        } else {
          // Display server-side validation errors
          const errors = response.errors;
          for (const field in errors) {
            const input = form.find(`[name="${field}"]`);
            input.addClass("is-invalid"); // Highlight invalid field
            input.siblings(".invalid-feedback").text(errors[field]); // Display error message
          }
        }
      },
      error: function (error) {
        // Reset button state
        saveButton.prop("disabled", false).html("Save Changes");

        const err =
          error.responseJSON?.message || "An error occurred. Please try again.";
        showNotification(err, false);
      },
    });
  });
}

// document ready
$(document).ready(function () {
  // Fetch base services on page load
  loadUnassociatedServicesForAddition();
  $("#searchAddServices").on("keyup", function () {
    const searchQuery = $(this).val();
    loadUnassociatedServicesForAddition(searchQuery);
  });

  loadBranchServicesForRemoval();
  $("#searchRemoveServices").on("keyup", function () {
    const searchQuery = $(this).val();
    loadBranchServicesForRemoval(searchQuery);
  });

  // Fetch branch services on page load
  loadBranchServicesForDisplay();
  $("#searchBranchService").on("keyup", function () {
    const searchQuery = $(this).val();
    loadBranchServicesForDisplay(searchQuery);
  });

  // Handle service selection and save
  handleServiceSelectionAndSave();

  // Handle service removal and save
  handleServiceRemovalAndSave();

  // Handle delete
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord([
      loadBranchServicesForDisplay,
      loadBranchServicesForRemoval,
      loadUnassociatedServicesForAddition,
    ]);
  });

  // Handle service update
  handleBranchServiceUpdate();
});
