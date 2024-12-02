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
          let serviceInfo = {
            id: service.id,
            name: service.name,
            duration: service.duration,
            base_price: service.base_price,
            branch_price: service.branch_price,
            status: service.status,
          };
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
                      onclick="openServiceModal(${serviceInfo})" >
                          Edit
                      </button>
                    <button class="btn btn-sm btn-danger"  onclick="configureDeleteModal('Service', '${
                      service.id
                    }', '/admin-app/api/service/delete/')">Delete</button>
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

// State to track selected service IDs
let selectedRemoveServiceIds = new Set();
let selectedAddServiceIds = new Set();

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

function openServiceModal(serviceInfo) {
  // Open the modal
  $("#editServiceModal").modal("show");
  console.log(serviceInfo);

  // Populate the form fields
  $("#serviceId").val(serviceInfo.id);
  $("#editServiceName").val(serviceInfo.name);
  $("#editServiceDuration").val(serviceInfo.duration);
  $("#editBranchPrice").val(serviceInfo.branch_price);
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
});
